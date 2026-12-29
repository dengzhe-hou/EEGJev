"""Locate locally held source segments without distributing segment tables."""
from pathlib import Path
from collections import defaultdict
import csv,json,os,pickle,re
import numpy as np
from scipy.io import loadmat
from scipy.signal import correlate
from .channels import CHANNELS,select_channels,referential_pairs,channel_index,UnusedSegment

SOURCES=tuple('asym bciciv chbmit dementia exo gal is mom photo sleep surprise vrnf'.split())

def rows(path):
    if path.is_file():
        with path.open() as f:
            for line in f:yield json.loads(line)

def write(path,items):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w') as f:
        for row in items:f.write(json.dumps(row,ensure_ascii=False)+'\n')

def tsv(path):
    with path.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))

def catalog(root,source):
    """Follow download-layout links. Prefer the first copy of each BIDS basename."""
    result={}
    for directory,dirs,files in os.walk(root,followlinks=True):
        dirs[:]=sorted(d for d in dirs if source=='dementia' or d!='derivatives')
        for name in sorted(files):
            if Path(name).suffix.lower() in ('.vhdr','.edf','.set','.mat','.tsv'):
                p=Path(directory)/name
                # Dementia uses the provider's derivatives, not raw unprocessed EEG.
                if name not in result or ('derivatives' in p.parts and 'derivatives' not in result[name].parts):result[name]=p
    return result

def scan(unified,source):
    for p in sorted((unified/source).glob('sub*/*.pkl')):
        with p.open('rb') as f:x=pickle.load(f)
        data=np.asarray(x['eeg_data']);n=data.shape[0 if source=='gal' else 1]
        info=x.get('label_info') or {'label':x['label']}
        info={k:(v.item() if hasattr(v,'item') else v) for k,v in info.items() if v is not None and str(v).strip() not in ('N/A','n/a','NA','nan','None','unknown','')}
        yield dict(task=source,subject=p.parent.name,path='Unified_EQA/'+str(p.relative_to(unified)),kind='rest' if p.stem.endswith('_rest') else 'task',samples=n,channels=data.shape[1 if source=='gal' else 0],fs=float(x['fs']),seconds=n/float(x['fs']),labels=info,status='ok',ch_names=list(x['ch_names']),native_file=x.get('source_file'),native_start=x.get('segment_start_seconds'))

def load_segment(unified,s):
    with (unified.parent/s['path']).open('rb') as f:d=pickle.load(f)
    x=np.asarray(d['eeg_data'],dtype=np.float64)
    return select_channels(s['task'],s['subject'],list(d['ch_names']),x.T if s['task']=='gal' else x)

def open_raw(path):
    import mne
    reader={'.vhdr':mne.io.read_raw_brainvision,'.edf':mne.io.read_raw_edf,'.set':mne.io.read_raw_eeglab}[path.suffix.lower()]
    return reader(path,preload=False,verbose='error')

def canonical_map(source,subject,names):
    wanted=CHANNELS[source]
    def key(n):return re.sub(r'^eeg[ -]','',n.strip().lower())
    canon={key(n):n for n in wanted}
    normalized=[canon.get(key(n),n) for n in names]
    pairs=referential_pairs(source,subject,normalized)
    if pairs is not None:return {c:[names[a],names[b]] for c,a,b in zip(wanted,*pairs)}
    ix=channel_index(source,subject,normalized)
    return {c:names[i] for c,i in zip(wanted,ix)}

def proposals(source,ss,files):
    """Return starts derivable from provider metadata and deterministic trial order."""
    out={};by=defaultdict(list)
    for s in ss:by[s['subject']].append(s)
    def assign(s,p,start,**extra):out[s['path']]=dict(file=p,start=float(start),**extra)
    for subject,mine in sorted(by.items()):
        mine.sort(key=lambda s:int(re.search(r'trial_?(\d+)',s['path'])[1]));pnum=int(subject[3:]);b=f'sub-{pnum:02d}'
        if source in ('chbmit','dementia','sleep'):
            for s in mine:
                if s['native_file'] in files and s['native_start'] is not None:assign(s,files[s['native_file']],s['native_start'])
        elif source in ('asym','surprise','vrnf','photo'):
            if source=='asym':groups={k:[s for s in mine if (s['kind']=='rest' if k=='rest' else s['labels'].get('task')==k)] for k in ('emotions','faces','houses','words','rest')};b=f'sub-{pnum:03d}'
            elif source=='surprise':groups={k:[s for s in mine if s['labels'].get('task_variant','').startswith(k)] for k in ('SiB','SiD')}
            elif source=='vrnf':groups={k:[s for s in mine if (s['kind']=='rest' if k=='resting' else s['labels'].get('valence','').startswith(k))] for k in ('control','negative','positive','resting')}
            else:groups={'photomark':mine};b=f'sub-{pnum:03d}'
            for task,segs in groups.items():
                prefix=f'{b}_task-{task}';event=files.get(prefix+'_events.tsv')
                if not event:continue
                ev=sorted(tsv(event),key=lambda r:float(r['onset']));p=files.get(prefix+('_eeg.vhdr' if source in ('asym','vrnf') else '_eeg.set'))
                if p is None:continue
                if source=='asym':
                    ev=sorted({(float(r['onset']),r.get('value','').strip()) for r in ev if r['trial_type'].startswith('Stimulus/')})
                    if task=='rest':ev=[r for r in ev if r[1] in ('1','2')]
                    for s,e in zip(segs,ev):assign(s,p,e[0])
                elif source=='vrnf':
                    ev=[r for r in ev if r['trial_type'].strip()==('126' if task=='resting' else '238')]
                    for s,e in zip(segs,ev):assign(s,p,e['onset'])
                else:
                    for kind in ('task','rest'):
                        selected=[s for s in segs if s['kind']==kind]
                        if source=='surprise':ev2=ev if kind=='task' else [dict(onset=0)]
                        else:ev2=[r for r in ev if (r['trial_type'].startswith('PHOTO') if kind=='task' else r['trial_type'].strip() in ('open eyes','closed eyes'))]
                        for s,e in zip(selected,ev2):assign(s,p,e['onset'])
        elif source=='mom':
            position=0
            for name in sorted(n for n in files if n.startswith(b+'_') and 'run-' in n and n.endswith('_events.tsv')):
                ev=sorted(tsv(files[name]),key=lambda r:float(r['onset']));p=files.get(name.replace('_events.tsv','_eeg.edf'))
                if p:
                    idx={int(re.search(r'trial_?(\d+)',s['path'])[1]):s for s in mine}
                    for k,onset in enumerate([0]+[float(r['onset']) for r in ev]):
                        if position+k in idx:assign(idx[position+k],p,onset)
                position+=len(ev)+1
        elif source=='exo':
            evfiles=sorted([p for n,p in files.items() if n.startswith(b+'_') and n.endswith('acq-rexstate_events.tsv')],key=lambda p:(re.search(r'ses-(\d+)',p.name)[1],re.search(r'task-([^_]+)',p.name)[1]))
            events=[]
            for e in evfiles:
                prefix=e.name.split('_acq-')[0];p=next((p for n,p in files.items() if n.startswith(prefix) and n.endswith('_eeg.edf')),None)
                if p:events.extend((p,r) for r in sorted(tsv(e),key=lambda r:float(r['onset'])))
            if len(events)!=len(mine):raise ValueError(f'{subject}: exo events {len(events)} != segments {len(mine)}')
            for s,(p,e) in zip(mine,events):assign(s,p,e['onset'],duration=float(e['duration']),integer_start=True)
        elif source=='is':
            tasks=[s for s in mine if s['kind']=='task'];events=[]
            for name in sorted(n for n in files if n.startswith(b+'_') and n.endswith('_events.tsv')):
                ev=[r for r in sorted(tsv(files[name]),key=lambda r:float(r['onset'])) if r['trial_type'].strip()!='rest'];p=files.get(name.replace('_events.tsv','_eeg.vhdr'))
                if p:events.extend((p,e) for e in ev)
            # The former test subject has an upstream subset of the provider
            # word trials. Only equal-length sequences permit an order join.
            if len(tasks)==len(events):
                for s,(p,e) in zip(tasks,events):assign(s,p,e['onset'])
        elif source=='gal':
            p=files.get(f'P{pnum}_AllLifts.mat')
            if p is None:continue
            d=loadmat(p,simplify_cells=True)['P'];cols=list(d['ColNames']);a=d['AllLifts']
            for s in mine:
                idx=int(re.search(r'trial_?(\d+)',s['path'])[1])-1;r=a[idx]
                run,lift=int(r[cols.index('Run')]),int(r[cols.index('Lift')]);f=files.get(f'WS_P{pnum}_S{run}.mat')
                if f:assign(s,f,(round((float(r[cols.index('tHandStart')])-(3 if s['kind']=='rest' else 0))*500)-1)/500,lift=lift,corrected=True)
        elif source=='bciciv':
            p=next((p for n,p in files.items() if f'ds1{chr(96+pnum)}' in n and '1000' in n),None)
            if p is None:continue
            mat=loadmat(p,simplify_cells=True);pos=np.asarray(mat['mrk']['pos']).ravel()
            for kind in ('task','rest'):
                for s,cue in zip([s for s in mine if s['kind']==kind],pos):assign(s,p,float(cue)/1000-(3 if kind=='rest' else 0),integer_start=True)
    return out

def ncc(x,t):
    t=t-t.mean();n=len(t);sd=t.std()
    if sd==0:return np.full(max(0,len(x)-n+1),-1.)
    c=correlate(x,t/sd,mode='valid',method='fft');cs=np.cumsum(np.r_[0.,x]);cs2=np.cumsum(np.r_[0.,x*x]);s=cs[n:]-cs[:-n];v=np.maximum((cs2[n:]-cs2[:-n])/n-(s/n)**2,1e-30)
    return c/(n*np.sqrt(v))

def locate(unified,source,segments,root,files,notch):
    """Provider metadata first, local then global correlation for absent locators."""
    guessed=proposals(source,segments,files);grouped=defaultdict(list);missing=[]
    for s in segments:
        g=guessed.get(s['path'])
        if g:grouped[g['file'],g.get('lift')].append((s,g))
        else:missing.append(s)
    # Missing metadata is resolved by waveform search, never by a frozen row table.
    is_rest_cache={}
    for s in missing:
        subject=int(s['subject'][3:]);prefixes=(f'sub-{subject:02d}_',f'sub-{subject:03d}_')
        candidates=[p for n,p in files.items() if n.startswith(prefixes) and p.suffix in ('.vhdr','.edf','.set')]
        template=load_segment(unified,s);best=(-1,None,None)
        if source=='is':
            subject_key=s['subject']
            if subject_key not in is_rest_cache:
                chunks=[]
                for p in candidates:
                    event=files.get(p.name.replace('_eeg.vhdr','_events.tsv'))
                    if event is None:raise FileNotFoundError('IS provider event table')
                    with open_raw(p) as raw:
                        cm=canonical_map(source,subject_key,raw.ch_names);wanted=[CHANNELS[source][i] for i in (0,len(CHANNELS[source])//2)];ix=[raw.ch_names.index(cm[c]) for c in wanted];fs=float(raw.info['sfreq']);n=round(2*fs)
                        for row in tsv(event):
                            kind='rest' if row['trial_type'].strip()=='rest' else 'task'
                            start=max(0,round(float(row['onset'])*fs)-1);stop=min(raw.n_times,start+n+2)
                            chunks.append((p,fs,start,raw.get_data(picks=ix,start=start,stop=stop),kind))
                if not chunks:raise ValueError('No native IS rest-event candidates')
                is_rest_cache[subject_key]=chunks
            t=template[[0,len(CHANNELS[source])//2],:min(template.shape[1],round(2*s['fs']))]
            for p,fs,start,x,kind in is_rest_cache[subject_key]:
                if kind!=s['kind']:continue
                for shift in range(3):
                    y=x[:,shift:shift+t.shape[1]]
                    if y.shape!=t.shape:continue
                    corr=float(np.mean([np.corrcoef(a,b)[0,1] if a.std() and b.std() else -1 for a,b in zip(t,y)]))
                    if corr>best[0]:best=(corr,p,(start+shift)/fs)
            if best[0]>=.95:
                g=dict(file=best[1],start=best[2]);grouped[g['file'],None].append((s,g))
                continue
            # One supplied former-test rest segment is not aligned to a rest
            # marker. Search the full recordings only for such unresolved rows.
            print('IS full-record search after event candidates',s['path'],best[0],flush=True)
            best=(-1,None,None)
        for p in candidates:
            with open_raw(p) as raw:
                cm=canonical_map(source,s['subject'],raw.ch_names);wanted=[CHANNELS[source][i] for i in (0,len(CHANNELS[source])//2)];ix=[raw.ch_names.index(cm[c]) for c in wanted];x=raw.get_data(picks=ix);t=template[[0,len(CHANNELS[source])//2],:min(round(2*raw.info['sfreq']),template.shape[1])]
                if x.shape[1]<t.shape[1]:continue
                c=(ncc(x[0],t[0])+ncc(x[1],t[1]))/2;j=int(np.argmax(c))
                if c[j]>best[0]:best=(float(c[j]),p,j/raw.info['sfreq'])
        if best[0]<.95:
            yield None,dict(segment=s['path'],reason='no_native_match',best_correlation=best[0]);continue
        g=dict(file=best[1],start=best[2]);grouped[g['file'],None].append((s,g))
    cached_ws_path=None;cached_ws=None
    for (path,lift),members in sorted(grouped.items(),key=lambda kv:str(kv[0])):
        subject=members[0][0]['subject'];kind={'.vhdr':'brainvision','.edf':'edf','.set':'eeglab','.mat':'gal_ws' if source=='gal' else 'bciciv_mat'}[path.suffix]
        if kind=='gal_ws':
            if path!=cached_ws_path:
                cached_ws=loadmat(path,simplify_cells=True)['ws'];cached_ws_path=path
            ws=cached_ws;names=list(ws['names']['eeg']);x=np.asarray(ws['win'][lift-1]['eeg'],dtype=np.float64).T;fs=500.;bounds=[];cm=canonical_map(source,subject,names);x=x[[names.index(cm[c]) for c in CHANNELS[source]]]
        elif kind=='bciciv_mat':
            mat=loadmat(path,simplify_cells=True);names=list(mat['nfo']['clab']);fs=float(mat['nfo']['fs']);x=np.asarray(mat['cnt'],dtype=np.float64).T;bounds=[];cm=canonical_map(source,subject,names);x=x[[names.index(cm[c]) for c in CHANNELS[source]]]
        else:
            with open_raw(path) as raw:
                fs=float(round(raw.info['sfreq'])) if source=='exo' else float(raw.info['sfreq']);names=raw.ch_names;cm=canonical_map(source,subject,names);needed=list(dict.fromkeys(n for p in cm.values() for n in ([p] if isinstance(p,str) else p)));data=raw.get_data(picks=[names.index(n) for n in needed]);idx={n:i for i,n in enumerate(needed)};x=np.stack([data[idx[p]] if isinstance(p,str) else data[idx[p[0]]]-data[idx[p[1]]] for p in cm.values()]);bounds=[float(t) for t,d in zip(raw.annotations.onset,raw.annotations.description) if 'boundary' in d.lower() or 'new segment' in d.lower()]
        rel=str(path.relative_to(root));rid=str((rel,lift));record=dict(source=source,recording=rid,path=rel,reader=kind,fs=round(fs),channels=list(CHANNELS[source]),channel_map=cm,reference_channels=[],notch_hz=notch,stored_unit_scale=1.,duration_s=x.shape[1]/fs,boundaries_s=bounds,segment_start_samples={},drop_s=2.)
        if lift is not None:record['lift']=lift
        accepted=[]
        for s,g in members:
            start=int(g['start']*fs) if g.get('integer_start') and source!='bciciv' else round(g['start']*fs)
            if not g.get('corrected') and source not in ('exo','bciciv','sleep'):
                t=load_segment(unified,s);t=t[[0,len(t)//2],:min(t.shape[1],round(2*fs))];probes=[]
                for offset in (-1,0,1):
                    a=start+offset;y=x[[0,len(x)//2],max(a,0):max(a,0)+t.shape[1]]
                    if a>=0 and y.shape==t.shape:
                        c=np.mean([np.corrcoef(z,w)[0,1] if z.std() and w.std() else -1 for z,w in zip(t,y)]);probes.append((float(c),a))
                if probes:
                    corr,a=max(probes)
                    if corr>=.95:start=a
                    else:
                        yield None,dict(segment=s['path'],reason='metadata_waveform_mismatch',best_correlation=corr);continue
            samples=int((g['start']+g['duration'])*100)-int(g['start']*100) if source=='exo' else s['samples']
            if start<0 or start+samples>x.shape[1]:
                yield None,dict(segment=s['path'],reason='segment_outside_recording');continue
            record['segment_start_samples'][s['path']]=start
            accepted.append(dict(s,fs=fs,samples=samples,seconds=samples/fs,recording=rid,native_start_sample=start))
        yield (record,x,accepted),None

def bciciv_segments(files):
    """Official cue classes and fixed task/rest spans, without a per-row plan."""
    names={'left':'left hand','right':'right hand','foot':'foot','left hand':'left hand','right hand':'right hand'}
    result=[]
    for person in (1,2,7):
        path=next((p for n,p in files.items() if f'ds1{chr(96+person)}' in n and '1000' in n),None)
        if path is None:raise FileNotFoundError(f'Official 1000 Hz calibration recording for subject {person}')
        mat=loadmat(path,variable_names=['mrk','nfo'],simplify_cells=True);fs=float(mat['nfo']['fs']);ys=np.asarray(mat['mrk']['y']).ravel();classes=list(mat['nfo']['classes']);channels=list(mat['nfo']['clab']);subject=f'sub{person}'
        if fs!=1000 or len(ys)!=200:raise ValueError('Wrong official calibration package')
        for i,y in enumerate(ys):
            for kind,duration in (('rest',3),('task',4)):
                label='resting state' if kind=='rest' else names[str(classes[0 if y==-1 else 1]).strip()]
                result.append(dict(task='bciciv',subject=subject,path=f'Unified_EQA/bciciv/{subject}/{subject}_trial_{i:04d}_{kind}.pkl',kind=kind,samples=int(duration*fs),channels=len(channels),fs=fs,seconds=float(duration),labels={'label':label},status='ok',ch_names=channels,native_file=None,native_start=None,official_labels=True))
    return result

def prepare_brainvision(root,target):
    """Create local BIDS companion references for the pinned IS headers.

    The provider's headers retain pre-BIDS companion names. Header/marker text
    is generated locally; EEG samples remain read-only links to the download.
    """
    files=catalog(root,'is')
    headers=[p for p in files.values() if p.suffix=='.vhdr']
    if not headers:raise FileNotFoundError('No IS BrainVision headers')
    for p in headers:
        relative=p.relative_to(root);dest=target/relative;dest.parent.mkdir(parents=True,exist_ok=True)
        eeg=p.with_suffix('.eeg');marker=p.with_suffix('.vmrk')
        if not eeg.is_file() or not marker.is_file():raise FileNotFoundError(f'Missing BIDS companions for {p.name}')
        text=p.read_text(encoding='utf-8',errors='surrogateescape')
        text=re.sub(r'^DataFile=.*$',lambda m:'DataFile='+eeg.name,text,flags=re.M)
        text=re.sub(r'^MarkerFile=.*$',lambda m:'MarkerFile='+marker.name,text,flags=re.M)
        dest.write_text(text,encoding='utf-8',errors='surrogateescape')
        mark=marker.read_text(encoding='utf-8',errors='surrogateescape')
        mark=re.sub(r'^DataFile=.*$',lambda m:'DataFile='+eeg.name,mark,flags=re.M)
        dest.with_suffix('.vmrk').write_text(mark,encoding='utf-8',errors='surrogateescape')
        link=dest.with_suffix('.eeg')
        if not link.exists():link.symlink_to(eeg.resolve())
    # Event tables are input metadata used to locate word and rest periods.
    for p in files.values():
        if p.name.endswith('_events.tsv'):
            dest=target/p.relative_to(root);dest.parent.mkdir(parents=True,exist_ok=True)
            if not dest.exists():dest.symlink_to(p.resolve())
    return target.resolve()

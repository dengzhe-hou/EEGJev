"""Project-authored pair/event construction and seven-source assembly."""
from pathlib import Path
from collections import defaultdict,Counter
import heapq,json,re,shutil
import numpy as np
from .native import SOURCES,rows,write,open_raw,catalog
from . import questions as Q

def save(p,d):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
def read(p):return json.loads(p.read_text())

def assemble(seven,out,registry):
    # The published seven-source package is an input and is never modified.
    sources=read(seven/'MANIFEST.json')['sources']
    records=[]
    for source in sources:
        candidates=list(seven.glob('tier_*/'+source));base=candidates[0] if candidates else seven
        records.extend(rows(base/'recordings.jsonl'))
        for folder in ('frozen_v13','new_tracks'):
            for p in sorted((base/folder).glob('*/*.jsonl')):
                target=out/p.relative_to(base);target.parent.mkdir(parents=True,exist_ok=True)
                if not target.exists():target.symlink_to(p.resolve())
    for source in SOURCES:records.extend(rows(out/f'build_records/{source}_recordings.jsonl'))
    write(out/'recordings.jsonl',records)
    save(out/'MANIFEST.json',dict(name='EEGJev-Bench',version='1.3-local-rebuild',sources=sorted(set(sources)|set(SOURCES)),status='generated',tracks=registry['tracks']))
    save(out/'metadata/tasks_v13.json',registry)
    specs=Path(__file__).resolve().parents[2]/'legacy_specs'
    save(out/'metadata/phrasings_v13.json',read(specs/'phrasings.json'))
    save(out/'metadata/scoring_exclusions.json',read(specs/'scoring_exclusions.json'))
    save(out/'FROZEN.json',dict(version='1.3',local_generated=True))

T1_SKIP = {"asym": 0, "chbmit": 318071, "exo": 1672307, "gal": 1791032, "mom": 2070558, "photo": 2256223, "sleep": 2276362, "surprise": 2444333, "vrnf": 2489986}


def t1(out,source,rng):
    metadata={w['window_id']:w for part in ('train','test') for w in rows(out/f'frozen_v13/{part}/{source}_windows.jsonl')};groups=defaultdict(lambda:defaultdict(list));seen=set();result=[]
    for part in ('train','test'):
        for q in rows(out/f'frozen_v13/{part}/{source}_questions.jsonl'):
            if q['track']!='D1' or not q['v13_task']:continue
            key=q['window_id'],q['attribute']
            if key in seen:continue
            seen.add(key);w=metadata[q['window_id']];groups[q['attribute'],q['length_s'],w['subject'],w['split']][q['answer']].append(w)
    for (attr,length,subject,split),labels in sorted(groups.items()):
        heap=[]
        for label,windows in sorted(labels.items()):
            rng.shuffle(windows);heapq.heappush(heap,(-len(windows),label,windows))
        while len(heap)>=2:
            na,la,wa=heapq.heappop(heap);nb,lb,wb=heapq.heappop(heap);a,b=wa.pop(),wb.pop();result.append(dict(pair_id=f'T1/{source}/{len(result)}',source=source,task=f'{source}-{attr}-{length}s',attribute=attr,length_s=length,subject=subject,split=split,windows=[a['window_id'],b['window_id']],labels=[la,lb],same_recording=a['recording']==b['recording']))
            if wa:heapq.heappush(heap,(-len(wa),la,wa))
            if wb:heapq.heappush(heap,(-len(wb),lb,wb))
    if source in SOURCES:write(out/f'new_tracks/data/t1_{source}.jsonl',result)
    return len(result)

def event_segments(out,source,old_splits,roots):
    splits=read(Path(__file__).resolve().parents[2]/'legacy_specs/subject_splits.json')[source]
    # Preserve provider labels for event transitions. The core question layer
    # has its own renaming and redundant-attribute logic.
    result=[]
    former=set(old_splits[source]['test_subjects']);former.update(read(Path(__file__).resolve().parents[2]/'legacy_specs/former_test_persons.json').get(source,[]))
    segments=list(rows(out/f'build_records/{source}_mapped_segments.jsonl'))
    def order(s):
        return (s['subject'] in former,s['subject'],int(re.search(r'trial_?(\d+)',s['path'])[1]) if s['subject'] in former else 0,s['path'])
    inputs=list(rows(out/f'build_records/{source}_input_segments.jsonl'));eye_labels,eye_drop=Q.vrnf_eyes_corrections(inputs)
    red=set(read(out/f'build_records/{source}_receipt.json')['structures']['redundant_attributes'].get(source,[]))
    photo={}
    if source=='photo':
        from build_legacy_v13 import photo_info
        photo=photo_info(inputs,catalog(roots[source],source))
    for s in sorted(segments,key=order):
        # The archived T2 recipe inventory contained former train/val people
        # and only segments for which a short-window candidate existed.
        if s['subject'] in former:continue
        labelled=dict(s,lab=Q.segment_labels(s,eye_labels,eye_drop))
        if not Q.labelled_windows([labelled],{source:red},photo,8):continue
        sp=next((sp for sp in ('train','val','test') if isinstance(splits.get(sp),list) and s['subject'] in splits[sp]),None)
        if sp is None:continue
        t=s['native_start_sample']/s['fs'];result.append(dict(person=s['subject'],split=sp,rec=s['recording'],start=t,end=t+s['samples']/s['fs'],labels=s['labels'],marker=t))
    return result

def consecutive(segs,attr,pad=0,change=None):
    by=defaultdict(list);out=[]
    for s in segs:
        if attr in s['labels']:by[s['rec']].append(s)
    for rec,v in by.items():
        v.sort(key=lambda s:s['start'])
        for x,y in zip(v,v[1:]):
            a,b=x['labels'][attr],y['labels'][attr]
            if a==b or (change and not change(a,b)) or abs(y['start']-x['end'])>.6:continue
            out.append(dict(person=y['person'],split=y['split'],rec=rec,t=y['start'],pre=x['start']+pad,post=y['end']-pad,kind=f'{a} -> {b}'))
    return out

def events(out,roots,old_splits):
    E={};allsegs={s:event_segments(out,s,old_splits,roots) for s in SOURCES if s not in ('bciciv','is')}
    E['asym/eyes (rest blocks, S1/S2 markers)']=('asym',consecutive(allsegs.get('asym',[]),'eyes',1))
    for word,condition in [('onset',lambda a,b:b=='seizure event'),('offset',lambda a,b:a=='seizure event')]:E['chbmit/seizure '+word]=('chbmit',consecutive(allsegs.get('chbmit',[]),'seizure_presence',change=condition))
    for source,attr,name in [('photo','frequency','flicker frequency change'),('photo','eyes','eyes (rest)'),('vrnf','eyes','eyes (rest)'),('gal','state','rest -> lift (HandStart)')]:E[source+'/'+name]=(source,consecutive(allsegs.get(source,[]),attr))
    ev=[];by=defaultdict(list)
    for s in allsegs.get('exo',[]):by[s['rec']].append(s)
    for rec,v in by.items():
        v.sort(key=lambda s:s['start'])
        for i in range(1,len(v)):
            x,y=v[i-1],v[i]
            if 'state' in x['labels'] and 'transition' in y['labels'] and abs(y['start']-x['end'])<=.1:
                post=y['end']
                if i+1<len(v) and 'state' in v[i+1]['labels'] and abs(v[i+1]['start']-y['end'])<=.1:post=v[i+1]['end']
                ev.append(dict(person=y['person'],split=y['split'],rec=rec,t=y['start'],pre=x['start'],post=post,kind=f"{x['labels']['state']} -> {y['labels']['transition']}"))
    E['exo/cued imagery transition onset']=('exo',ev)
    # Full hypnograms, not just the upstream sampled 30-second segments.
    import mne
    stage={'Sleep stage W':'Wake','Sleep stage 1':'N1','Sleep stage 2':'N2','Sleep stage 3':'N3','Sleep stage 4':'N3','Sleep stage R':'REM'};ev=[];seen=set()
    records={r['recording']:r for r in rows(out/'build_records/sleep_recordings.jsonl')}
    for s in allsegs.get('sleep',[]):
        if s['rec'] in seen:continue
        seen.add(s['rec']);r=records[s['rec']];p=roots['sleep']/r['path'];hyp=sorted(p.parent.glob(p.name[:6]+'*Hypnogram.edf'))
        if len(hyp)!=1:raise ValueError(f'No unique hypnogram for {p.name}')
        ann=mne.read_annotations(hyp[0]);runs=[]
        for t,d,label in zip(ann.onset,ann.duration,ann.description):
            lab=stage.get(label)
            if runs and runs[-1][0]==lab and abs(runs[-1][2]-t)<1e-6:runs[-1][2]=float(t+d)
            else:runs.append([lab,float(t),float(t+d)])
        for a,b in zip(runs,runs[1:]):
            if a[0] is not None and b[0] is not None and abs(a[2]-b[1])<1e-6:ev.append(dict(person=s['person'],split=s['split'],rec=s['rec'],t=b[1],pre=a[1],post=b[2],kind=f'{a[0]} -> {b[0]}'))
    E['sleep/stage change (full hypnograms)']=('sleep',ev)
    order=['asym/eyes (rest blocks, S1/S2 markers)','chbmit/seizure onset','chbmit/seizure offset','photo/flicker frequency change','photo/eyes (rest)','vrnf/eyes (rest)','exo/cued imagery transition onset','gal/rest -> lift (HandStart)','sleep/stage change (full hypnograms)']
    return {k:E[k] for k in order}

def public_rng_tail(out,source):
    """Locate the supplied public placement pairs in the fixed random stream."""
    rng=np.random.default_rng(20261120);consumed=0;groups=defaultdict(dict)
    for r in rows(out/f'new_tracks/validated/T2_{source}.jsonl'):groups[r['group_id']][r['answer_index']]=r
    for group,pair in sorted(groups.items(),key=lambda kv:tuple(map(int,kv[0].rsplit('/',2)[1:]))):
        if set(pair)!={0,1}:raise ValueError('Incomplete public presentation pair')
        length=pair[0]['length_s'];target=((pair[0]['start_s']-pair[1]['start_s'])/length-.5)*16
        for _ in range(1000000):
            u0,u1=rng.uniform(-1,1,size=2);consumed+=2
            if abs((u1-u0)-target)<1e-10:break
        else:raise ValueError('Published placement pair not found in fixed seed stream')
    return rng,consumed

def build_tracks(out,roots,sources,old_splits):
    t1counts={}
    for source,n in T1_SKIP.items():
        rng=np.random.default_rng(20261119)
        if n:rng.bit_generator.advance(n // 2)
        if n % 2:rng.integers(0, 2**32, dtype=np.uint32)
        t1counts[source]=t1(out,source,rng)
    build_t2(out,roots,t1counts,old_splits)

def build_t2(out,roots,t1counts,old_splits):
    records={(r['source'],r['recording']):r for r in rows(out/'recordings.jsonl')};rng=np.random.default_rng(20261120);result=defaultdict(list);E=events(out,roots,old_splits);checks=Counter()
    # Consume HBN's published placement sequence. Each observed public offset
    # identifies the following RNG draw, including omitted invalid placements.
    rng,consumed=public_rng_tail(out,'hbn');deprest_draws=None
    for name,(source,ev) in E.items():
        if source=='sleep':rng,deprest_draws=public_rng_tail(out,'deprest')
        for i,e in enumerate(ev):
            r=records[source,e['rec']];duration=r['duration_s']
            for length in (8,16,30):
                need=13*length/16;lo=e['t']-need;hi=e['t']+need
                if lo<max(e['pre'],2) or hi>min(e['post'],duration-.5) or any(lo-.1<t<hi+.1 for t in r['boundaries_s'] if t>2):continue
                group=f'T2/{name}/{i}/{length}';pair=[]
                for half in (0,1):
                    offset=length*(.25+.5*half)+rng.uniform(-length/16,length/16);pair.append(dict(question_id=f'{group}/{half}',group_id=group,source=source,task=f'{name}/{length}s',subject=e['person'],split=e['split'],recording=e['rec'],start_s=e['t']-offset,length_s=length,event_s=e['t'],event_offset_s=offset,answer_index=half,event_kind=e['kind'],metadata_only=True,question='In which half did '+{'asym':'the eye state change?','chbmit':'the seizure '+('begin?' if 'onset' in name else 'end?'),'photo':'the flicker frequency change?' if 'frequency' in name else 'the eye state change?','vrnf':'the eye state change?','exo':'the walking-imagery transition cue occur?','gal':'the grasp-and-lift action begin?','sleep':'the scored sleep stage change?'}[source],options=['first half','second half']))
                result[source].extend(pair)
    # Native validation is per recording and discards both linked presentations
    # if either placement is invalid. No waveform cache is distributed here.
    from eeg_jev.benchmark.v13_signal import read_native,flat_runs,check_window
    for source,rr in result.items():
        by=defaultdict(list)
        for r in rr:by[r['recording']].append(r)
        valid=[]
        for rec,mine in sorted(by.items()):
            record=records[source,rec];x,fs,bounds=read_native(roots[source],record);runs=flat_runs(x,fs);pairs=defaultdict(list)
            for r in mine:pairs[r['group_id']].append(r)
            for pair in pairs.values():
                reasons=[]
                for r in pair:
                    try:check_window(x,fs,runs,bounds,r['start_s'],r['length_s'],2.,True)
                    except ValueError as e:reasons.append(str(e))
                if reasons:checks.update(reasons)
                else:
                    for r in pair:r.update(native_boundary_header_check='PASS',all_samples_validated=True,event_id=r['group_id'].rsplit('/',1)[0]);valid.append(r)
            del x
        write(out/f'new_tracks/validated/T2_{source}.jsonl',valid)
    save(out/'build_records/tracks_receipt.json',dict(T1_pairs=t1counts,T2_presentations={s:len(v) for s,v in result.items()},T2_native_rejections=dict(checks),HBN_rng_draws=consumed,DEPREST_rng_draws=deprest_draws))

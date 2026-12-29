#!/usr/bin/env python3
"""Generate legacy v1.3 metadata from locally downloaded UniEQA and provider EEG.

No network requests are made. Generated labels and locators stay in --out.
Install the public bench/requirements-build.txt and put this bench beside the
public benchmark Python modules before running this command.
"""
import argparse,json,sys,time,shutil,os
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from eeg_jev.benchmark.v13_signal import check_window,flat_runs
from legacy import questions as Q,d3
from legacy.order import subject_order,window_key
from legacy.native import SOURCES,scan,catalog,locate,rows,write,tsv,bciciv_segments,prepare_brainvision,load_segment

SPECS=Path(__file__).resolve().parents[1]/'legacy_specs'

def read(p):return json.loads(p.read_text())
def save(p,d):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def cell(q):return f"{q['source']}-{q['attribute']}-{q['length_s']}s"

def role(s,splits,helper_val):
    spec=splits[s['task']]
    if spec.get('mode')=='segments':return 'val' if s['path'] in helper_val else 'train'
    for sp in ('train','val','test'):
        if s['subject'] in spec[sp]:return sp
    raise ValueError(f"No project split for {s['task']}/{s['subject']}")

def corrected(ss):
    vl,vd=Q.vrnf_eyes_corrections(ss)
    return [dict(s,lab=Q.segment_labels(s,vl,vd)) for s in ss]

def photo_info(ss,files):
    result={}
    by=defaultdict(list)
    for s in ss:by[s['subject']].append(s)
    for subject,mine in by.items():
        b=f'sub-{int(subject[3:]):03d}';f=files.get(b+'_task-photomark_events.tsv')
        if f is None:continue
        ev=[(float(r['onset']),r['trial_type'].strip()) for r in tsv(f)];photos=[t for t,v in ev if v.startswith('PHOTO')];eyes=[t for t,v in ev if v in ('open eyes','closed eyes')];marks=sorted(t for t,v in ev if v=='Photo/HV mark');trains=[]
        for t0 in photos:
            end=None
            for m in (m for m in marks if m>=t0-.1):
                if m-(t0 if end is None else end)>1:break
                end=m
            if end is not None and end>t0:trains.append((t0,end))
        for kind,onsets in (('task',photos),('rest',eyes)):
            segs=sorted((s for s in mine if s['kind']==kind),key=lambda s:int(__import__('re').search(r'trial_?(\d+)',s['path'])[1]))
            if len(segs)!=len(onsets):raise ValueError(f'{subject}: {len(segs)} photo {kind} segments vs {len(onsets)} events')
            for s,t in zip(segs,onsets):result[s['path']]=dict(onset=t,trains=trains,marks=marks)
    return result

def helper_segments(ss,oldtest):
    by=defaultdict(list)
    for s in ss:
        if s['subject'] not in oldtest:by[s['subject'],s['kind']].append(s['path'])
    out=set()
    import re
    for v in by.values():
        v.sort(key=lambda p:int(re.search(r'trial_?(\d+)',p)[1]));out.update(v[-max(1,(15*len(v)+50)//100):])
    return out

def d3_questions(raw,opts):
    for q in raw:
        k=q['source'],q['attribute']
        if k not in d3.ASKED_AS_D3:continue
        value=q['value'] if q['qtype']=='scalar' else q['levels'][q['level_index']]
        try:label=d3.bin_label(*k,value)
        except d3.OutsideBins:continue
        options=opts.get((q['attribute'],q['length_s']),[])
        if label not in options:continue
        r={k:q[k] for k in ('window_id','source','length_s','question','attribute')}
        r.update(track='D3',qtype=d3.BINS[k]['qtype'],options=options,answer=label,answer_index=options.index(label),ordered=True)
        if r['qtype']=='binned_scalar':r.update(unit=q['unit'],value=q['value'])
        yield r

def build_source(source,unified,root,out,splits,old_splits,registry,notch):
    work=out/'build_records';work.mkdir(parents=True,exist_ok=True);receipt=work/(source+'_receipt.json')
    if receipt.exists():return read(receipt)
    start=time.monotonic();files=catalog(root,source);ss=bciciv_segments(files) if source=='bciciv' else list(rows(work/(source+'_input_segments.jsonl'))) if (work/(source+'_input_segments.jsonl')).exists() else list(scan(unified,source))
    write(work/(source+'_input_segments.jsonl'),ss)
    exclusions=Counter();kept=[]
    for s in ss:
        reason=None
        if s['subject'] in Q.EXCLUDED_SUBJECTS.get(source,set()):reason='artificial recording'
        elif source=='bciciv' and s['subject']=='sub6':reason='not in the frozen helper source'
        elif source=='mom' and s['kind']=='rest':reason='unknown rest origin'
        if reason:exclusions[reason]+=1
        else:kept.append(s)
    ss=kept;oldtest=set(old_splits[source]['test_subjects'])
    # dementia/photo project-specific former test membership affects structure training only.
    oldtest.update(read(SPECS/'former_test_persons.json').get(source,[]))
    if source=='sleep':
        kept=[]
        for s in ss:
            if s['subject'] in oldtest:
                prefix=load_segment(unified,s)[:2,:round(2*s['fs'])]
                if prefix.shape[1] and np.all(np.ptp(prefix,axis=1)==0):
                    exclusions['former test epoch with constant two-channel prefix']+=1
                    continue
            kept.append(s)
        ss=kept
    hv=helper_segments(ss,oldtest);photo=photo_info(ss,files) if source=='photo' else {}
    labelss=corrected(ss);train=[s for s in labelss if s['subject'] not in oldtest]
    red,pairs,options,train_wins,meta=Q.structures(train,photo,8)
    rawtrain,_wr,_u=Q.emit(train_wins,options,pairs)
    d3cells=defaultdict(set)
    for q in rawtrain:
        if q['track']=='D3' and (q['source'],q['attribute']) in d3.ASKED_AS_D3:
            value=q.get('value',q.get('levels',[None])[q.get('level_index',0)])
            try:d3cells[q['attribute'],q['length_s']].add(d3.bin_label(q['source'],q['attribute'],value))
            except d3.OutsideBins:pass
    d3opts={k:[v for v in d3.labels(source,k[0]) if v in vs] for k,vs in d3cells.items() if len(vs)>1}
    del rawtrain,train_wins
    accepted={};records=[];native_rejections=[];native_segments=[];labs={s['path']:s['lab'] for s in labelss}
    native_ss=[]
    for s in ss:
        if source=='asym' and s['subject']=='sub99':exclusions['different montage']+=1
        elif source=='surprise' and s['subject']=='sub2' and s['ch_names']==[f'EEG {i:03d}' for i in range(16)]:exclusions['unconfirmed channel order']+=1
        else:native_ss.append(s)
    # Map all segments. Locators are generated here and are never part of dist.
    for bundle,error in locate(unified,source,native_ss,root,files,notch):
        if error:native_rejections.append(error);continue
        record,x,segs=bundle;runs=flat_runs(x,record['fs']);records.append(record)
        for s in segs:
            native_segments.append(s)
        # Use original project label correction rules with corrected exo duration.
        csegs=corrected(segs) if source!='vrnf' else [dict(s,lab=labs[s['path']]) for s in segs]
        for s,w,offset,lab in Q.labelled_windows(csegs,red,photo,8):
            a=s['native_start_sample']/record['fs']+offset
            try:check_window(x,record['fs'],runs,record['boundaries_s'],a,w,2.,False)
            except ValueError as e:exclusions[str(e)]+=1;continue
            wid=Q.window_id(s['path'],offset,w)
            accepted[wid]=(s,w,offset,lab,record)
        del x
        print(source,'record',record['recording'],'windows',len(accepted),flush=True)
    # Upstream lexical file order, former train partition first, then former test.
    original_order=subject_order(source,old_splits,read(SPECS/'former_test_persons.json'))
    wins=sorted(accepted.values(),key=lambda v:window_key(dict(source=source,subject=v[0]['subject'],segment=v[0]['path'],length_s=v[1],start_s=v[2]),original_order))
    qs,ws,_=Q.emit([(s,w,a,lab) for s,w,a,lab,r in wins],options,pairs)
    dqs=list(d3_questions((q for q in qs if q['track']=='D3'),d3opts))
    window_rank={Q.window_id(s['path'],a,w):i for i,(s,w,a,lab,r) in enumerate(wins)}
    qs=[q for q in qs if q['track']!='D3']+dqs
    qs.sort(key=lambda q:(*original_order[accepted[q['window_id']][0]['subject']][:2],q['track']=='D3',window_rank[q['window_id']]))
    info={wid:(s,r) for wid,(s,w,a,lab,r) in accepted.items()}
    for row in ws:
        s,r=info[row['window_id']];row.update(split=role(s,splits,hv),recording=r['recording'],abs_start_s=round(s['native_start_sample']/r['fs']+row['start_s'],4),recording_s=round(r['duration_s'],3),standardization='per channel over this window',preprocessing='whole native recording, fixed notch, resample to 200 Hz, per-window standardization');row.pop('channels',None)
    wm={w['window_id']:w for w in ws};questions=defaultdict(list);windows=defaultdict(list);held=read(SPECS/'phrasings.json')['attributes']
    valn=Counter(cell(q) for q in qs if q['track']=='D1' and wm[q['window_id']]['split']=='val');valrank=Counter();caps=defaultdict(list)
    for q in qs:
        if cell(q)=='surprise-state-1s':continue
        sp=wm[q['window_id']]['split'];part='test' if sp=='test' else 'train';q.update(split=sp,v13_task=cell(q) in registry['tracks'][q['track']]['cells']);questions[part].append(q)
        if part=='train' and q['track'] in ('D1','D2'):
            if sp=='train':caps[part].append(q)
            elif q['track']=='D1':
                c=cell(q);step=max(1,int(np.ceil(valn[c]/300)))
                if valrank[c]%step==0:caps[part].append(q)
                valrank[c]+=1
    for w in ws:windows['test' if w['split']=='test' else 'train'].append(w)
    for part in ('train','test'):
        write(out/f'frozen_v13/{part}/{source}_windows.jsonl',windows[part]);write(out/f'frozen_v13/{part}/{source}_questions.jsonl',questions[part])
        if part=='train':write(out/f'frozen_v13/{part}/{source}_questions_train_valcap300.jsonl',caps[part])
        else:write(out/f'frozen_v13/{part}/{source}_questions_heldout_phrasing.jsonl',(dict(q,track='D1h',question=text,heldout_phrasing=i,v13_task=cell(q) in registry['tracks']['D1h']['cells']) for q in questions[part] if q['track']=='D1' for i,text in enumerate(held[q['attribute']]['heldout'])))
    write(work/(source+'_recordings.jsonl'),records);write(work/(source+'_mapped_segments.jsonl'),native_segments);write(work/(source+'_unresolved.jsonl'),native_rejections)
    report=dict(source=source,segments=len(ss),mapped_segments=len(native_segments),recordings=len(records),windows=len(ws),questions=len(qs),unresolved_segments=len(native_rejections),excluded=dict(exclusions),seconds=time.monotonic()-start,structures=meta)
    save(receipt,report);return report

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--unieqa',type=Path,required=True,help='Unified_EQA directory at the pinned revision');ap.add_argument('--subject-splits',type=Path,required=True,help='subject_splits.json from the same UniEQA snapshot');ap.add_argument('--raw-config',type=Path,required=True,help='JSON with roots mapping each source to its download directory');ap.add_argument('--seven-source',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True);config=read(args.raw_config);roots={s:(args.raw_config.parent/Path(p)).resolve() for s,p in config['roots'].items()};registry=read(SPECS/'tasks_v13.json');splits=read(SPECS/'subject_splits.json');old_splits=read(args.subject_splits);notches=read(SPECS/'notch.json');reports=[]
    if 'is' in SOURCES:roots['is']=prepare_brainvision(roots['is'],args.out/'prepared_native/is')
    for source in SOURCES:reports.append(build_source(source,args.unieqa.resolve(),roots[source],args.out,splits,old_splits,registry,notches[source]))
    from legacy.tracks import assemble,build_tracks
    assemble(args.seven_source,args.out,registry)
    build_tracks(args.out,roots,SOURCES,old_splits)
    save(args.out/'raw.json',dict(roots={s:os.path.relpath(p,args.out) for s,p in roots.items()},recordings='recordings.jsonl'))
    save(args.out/'BUILD_LEGACY.json',dict(status='generated',sources=reports,unieqa_revision='f6626a91a8165799ee3256c15a074719c96b0272'))

if __name__=='__main__':main()

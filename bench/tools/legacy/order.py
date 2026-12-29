"""Original inventory and question ordering, derived from public split lists."""
from collections import Counter
import math,json
from pathlib import Path
from .native import rows,write

def subject_order(source,upstream,former):
    split=upstream[source];moved=set(former.get(source,[]))
    train=[p for p in split['train_subjects'] if p not in moved]
    test=list(split['test_subjects'])+[p for p in split['train_subjects'] if p in moved and p not in split['test_subjects']]
    intermediate=set(json.loads((Path(__file__).resolve().parents[2]/'legacy_specs/intermediate_test_persons.json').read_text())['sources'][source])
    return {p:(int(p in intermediate),part,i) for part,people in enumerate((train,test)) for i,p in enumerate(people)}

def window_key(w,order):
    offset=w['start_s']
    if w['source']=='chbmit' and w['segment'].endswith('_rest.pkl'):offset=-offset
    return (*order[w['subject']],w['segment'],w['length_s'],offset)

def restore_core(out,source,upstream,former):
    order=subject_order(source,upstream,former);windows={};parts={}
    for part in ('train','test'):
        path=out/f'frozen_v13/{part}/{source}_windows.jsonl';ww=sorted(rows(path),key=lambda w:window_key(w,order));parts[part]=ww
        windows.update((w['window_id'],w) for w in ww);write(path,ww)
    ranks={w['window_id']:i for i,w in enumerate(sorted(windows.values(),key=lambda w:window_key(w,order)))}
    for part in ('train','test'):
        path=out/f'frozen_v13/{part}/{source}_questions.jsonl';qs=list(rows(path))
        qs.sort(key=lambda q:(*order[windows[q['window_id']]['subject']][:2],q['track']=='D3',ranks[q['window_id']]))
        write(path,qs)
        if part=='test':
            held=out/f'frozen_v13/{part}/{source}_questions_heldout_phrasing.jsonl'
            hh=sorted(rows(held),key=lambda q:ranks[q['window_id']]);write(held,hh)
        else:
            def cell(q):return f"{q['source']}-{q['attribute']}-{q['length_s']}s"
            counts=Counter(cell(q) for q in qs if q['track']=='D1' and q['split']=='val');rank=Counter()
            def cap():
                for q in qs:
                    if q['track'] not in ('D1','D2'):continue
                    if q['split']=='train':yield q
                    elif q['track']=='D1':
                        key=cell(q)
                        if rank[key]%math.ceil(counts[key]/300)==0:yield q
                        rank[key]+=1
            write(out/f'frozen_v13/{part}/{source}_questions_train_valcap300.jsonl',cap())

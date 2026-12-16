"""FAIR50-PREFIX: standalone regression extension; do not modify FAIR49."""
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import islice
from pathlib import Path
import lra032c_C_Q5_exec as base
import lra032c_C_Q5_fair49 as fair

PINS=((base,'a1464623b84e0c430073189a607db284fc281a52','823e5c80056a96bedb29ffab41f9b6845a143be5f2cc2fee118e7e5e38d20f0d'),
      (fair,'76e71c26573fb26954d2e65083d90d378e53fa91','06abcfbba0a9f434569df64b84c8150fcca78ad6466f25c755f4a0eb07b26a60'))
checks=0

def ck(test):
    global checks
    assert test
    checks+=1

def verify(tag,a,bias,spacing,horizon,roots):
    N=len(a)-1
    def name(): return base.fixture_name(a,N,bias)
    trace=[]; output=[]; events=[]; queued=[]; hist={}; live={}; emitted=0
    cuts=set(); partial=[]; mixed=[]; batch_sizes=[]; had_empty=False
    def observe(*event):
        trace.append(event)
        if event[0] in ('insert','delete'): events.append(event)
    iterator=fair.stream(name(),N,spacing,observe)
    for cut,symbol in enumerate(islice(iterator,horizon),1):
        output.append(symbol)
        if symbol[0]!='blank':
            ck(emitted<len(events))
            op,t,i,x=events[emitted]
            if op=='insert':
                ck(i==len(hist)+1)
                ck(not hist or x<min(hist.values()) or x>max(hist.values()))
                ck(symbol==('I',i,'L' if hist and x<min(hist.values()) else 'R'))
                hist[i]=live[i]=x
            else:
                ck(symbol==('D',i) and i in live and live[i]==x)
                ck(x not in roots); del live[i]
                had_empty |= not live
            emitted+=1
        # No symbol is compared against an unconsumed diagnostic event.
        tail=events[emitted:]
        ck(0<=len(tail)<=N-1)
        ck(len(hist)<=N)
        ck(all(x in live.values() for x in hist.values() if x in roots))
        if tail:
            ck(symbol[0]!='blank' and all(e[1]==events[emitted-1][1] for e in tail))
            partial.append(cut)
            cuts.update((cut-1,cut,cut+1))
            if symbol[0]=='D' and any(e[0]=='insert' for e in tail): mixed.append(cut)
    ck(not events[emitted:])  # deliberately chosen fixture-final horizon only
    ck(sorted(live.values())==sorted(roots))
    ck(hist[base.survivor(output)]==min(roots))
    ck(bool(partial))
    # Replay every cut immediately before, within or after a multi-event batch.
    for cut in sorted(cuts):
        newtrace=[]
        replay=list(islice(fair.stream(name(),N,spacing,lambda *x:newtrace.append(x)),cut))
        ck(replay==output[:cut])
        q=[e for e in newtrace if e[0] in ('insert','delete')]
        n=sum(s[0]!='blank' for s in replay)
        ck(q==events[:len(q)])
        ck(0<=len(q)-n<=N-1)
        ck((len(q)>n)==(cut in partial))
    print(tag,'bias',bias,'spacing',spacing,'partial',partial,'mixed',mixed,
          'replayed',sorted(cuts),'events',events,'final',sorted(live.values()),'temporary_empty',had_empty,flush=True)
    return partial,mixed

def main():
    for mod,git,sha in PINS:
        data=Path(mod.__file__).read_bytes()
        ck(sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==git)
        ck(sha256(data).hexdigest()==sha)
    p,m=verify('original-cut406',[-5,1,-5,1],1,128,2000,[5])
    ck(406 in p and not m)
    a=base.multiply(base.multiply([-F(1,2),1],[-F(1,2),1]),[1,-2,1])
    for bias in (-1,0,1):
        p,m=verify('double-boundary-and-interior',a,bias,128,2500,[1])
        ck(len(p)==3 and not m)
    a=base.multiply([-F(1,256),1],[-1,1])
    p,m=verify('delete-plus-insert',a,0,68,500,[1])
    ck(p==m==[325])
    print('PASS',checks,'exact assertions')

if __name__=='__main__': main()

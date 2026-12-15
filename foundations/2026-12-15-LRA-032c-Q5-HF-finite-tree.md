# Effective finite-tree presentation of extreme-insertion minimum A3
2026-12-15 | LRA-032c-Q5-HF. Evidence: independently reconstructed strong reductions and independent finite enumeration. Dependency: [Q5 extreme insertion](2026-12-15-LRA-032c-Q5-extreme-insertion-minimum.md), [certified-square compiler](2026-12-15-LRA-032c-Q5-T2-certified-square.md). This is a presentation, not a claim of a novel degree or of identification with a canonical Hertling forest.

Define A3 as the discrete label of the least permanent survivor in a valid stream: sequential insertions of labels 1,2,3 at historical extremes (including deleted labels); irreversible deletion of live labels; temporary empty states allowed, but a permanent survivor required.

Construct a rooted tree whose vertices are nonblank legal histories beginning with insertion I1 and ending with a nonempty live set. Each is labeled by its first live label in historical order. Its parent is its longest proper prefix with nonempty live set; the edge records the intervening events. Histories are extendible to a legal stream by idling forever. The tree is finite: no more than three insertions and two deletions.

A total Baire-space function F on this tree starts at I1, interprets each natural number as the index of a child if valid (otherwise idle), and returns the label of the eventual vertex. Fix any computable ordering of children. A3 <=sW F: wait for I1, then simulate history, emitting idle during empty states and emitting the index of the next nonempty-state child when it occurs. The input is valid, so waiting for I1 terminates and the final live state is represented. F <=sW A3: emit I1, translate each transition to the recorded finite sequence of events, and idle to blanks. Buffer finite event batches in order. All resulting streams are legal and have a permanent survivor. In both directions the final label is unchanged and no original input is required by the postprocessor.

For a vertex v, the streams ending at v are the open reach-v set minus the union of the open reach-child sets. These are Delta^0_2; the finite label fibers are finite unions of these sets.

Independent enumeration (JavaScript, no external dependencies):
```js
const nodes=[],depths={},labels={};let leaves=0;
function visit(order,live,h,lastDepth){
  const record=live.length>0, d=lastDepth+1;
  if(record){
    const label=order.find(x=>live.includes(x));
    nodes.push(h); depths[d]=(depths[d]||0)+1;
    labels[label]=(labels[label]||0)+1;
  }
  const children=[];
  if(order.length<3){
    const j=order.length+1;
    children.push([[j,...order],[...live,j],"L"+j],
      [[...order,j],[...live,j],"R"+j]);
  }
  if(order.length-live.length<2)
    for(const j of live)
      if(!(order.length===3&&live.length===1))
        children.push([order,live.filter(x=>x!==j),"D"+j]);
  if(record&&!children.length)leaves++;
  for(const [o,l,e] of children)
    visit(o,l,[...h,e],record?d:lastDepth);
}
visit([1],[1],["I1"],-1);
console.log(nodes.length,depths,labels,leaves);
```
Result: 97 vertices, depth counts 1,4,16,36,40; label counts 23,30,44; 60 leaves. Counts are finite corroboration, not the proof of the reductions.

Prior art: Peter Hertling, [Forests describing Wadge degrees and topological Weihrauch degrees of certain classes of functions and relations](https://doi.org/10.3233/COM-190255), Computability 9 (2020), 249–307. Finite labeled-tree descriptions and topological classifications are established. The explicit computable transformations above do not rely on converting a continuous classification into an effective one. The exact canonical reduced-forest identity and its comparison with known degrees require full-text verification; no priority or originality conclusion follows.

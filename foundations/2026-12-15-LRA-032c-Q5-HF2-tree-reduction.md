# Finite-tree reduction of the third-order extreme-insertion minimum
2026-12-15 | LRA-032c-Q5-HF2. Evidence: internally reconstructed effective comparison theorem and independent finite enumeration. Dependencies: [Q5](2026-12-15-LRA-032c-Q5-extreme-insertion-minimum.md), [97-node presentation](2026-12-15-LRA-032c-Q5-HF-finite-tree.md). The differential equivalence is ordinary; the strong comparisons here concern the finite-tree representatives, not a strong equivalence to the differential problem.

For a finite rooted tree T with discrete node labels, F_T starts at the root and reads a Baire-space stream of child indices (all other symbols idle). It outputs the label of the eventual node. Reflexive ancestry is denoted by <=.

**Comparison lemma.** F_S <=W F_T iff there is a map h of nodes preserving reflexive ancestry such that whenever u<=v and label_T(h(u))=label_T(h(v)), then label_S(u)=label_S(v). Strong reducibility instead requires one global map d of output labels with d(label_T(h(u)))=label_S(u) everywhere.

For sufficiency, follow the source history and emit the finite path to h(root), then the paths to the mapped children, buffering in order. Given the oracle label, scan the source history until the first matching mapped label; the eventual node guarantees termination and branch compatibility guarantees the answer. For strong reduction use d alone. For necessity, choose a canonical discrete oracle name for each label. At the all-idle source stream the preprocessor reaches a final target node. Take a finite source prefix fixing this target path and the postprocessor's first answer code on that label. For each source child extend the prefix by its transition and idle forever; the target final node is a descendant. Extend its prefix to fix the new path and answer, and recurse. A repeated target label on a branch must give the previously fixed source answer. In the strong case the postprocessor on canonical names gives a global decoder. This argument also applies to continuous reductions; finite witnesses implement computable reductions for these presentations.

**Concrete comparisons.** Write x(children) for a labeled node. Let U=1(2(1(3(1)),3(2(1))),3(1(2))) and V=1(2(1(3(1)),3(2(1)))). U has 11 vertices, V eight. The original 97-node tree T is label-preservingly equivalent to U by the recursive comparison below. V embeds in U; the extra path 1312 of U maps to 1213 in V with branch decoder 1->1, 2->3, 3->2. Thus A3 ==sW F_U ==W F_V. But F_U is not strongly reducible to F_V: a global decoder must be a permutation of three labels. The two length-five paths must map positionwise to length-five paths, fixing labels 1 and 2 and hence 3; then 1312 cannot map to either path of V. Therefore F_V <sW F_U.

The five-node chains 12131 and 12321 are mutually ordinarily incomparable: each would require a positionwise map, violating consistency of repeated labels. The chain 12321 alone cannot compute U, whereas it embeds in U. The alternating binary chain 12121 reduces to U with a label decoder, but U cannot reduce to it because a path uses three different labels. U and the four-distinct-label chain 1234 are incomparable: the latter requires four different labels on a branch, and the former requires five distinct successive nodes. The five-distinct-label chain 12345 computes U ordinarily, using its labels to record each successive answer change; U cannot compute it. Strong U->12345 is impossible since the two length-five paths require different decodings at their third positions. These yield the stated ordinary B5 < A3 < M5 and incomparability with M4.

**Reproducible independent check (JavaScript).** The recurrence accepts a pair (s,t) with an inherited partial dictionary P iff the labels are consistent and each source child can map to some reflexive descendant of t under the extended dictionary. The dictionary is local to a branch. For fixed label preservation initialize with identity; for strong comparison enumerate all global maps. The following standalone checker builds T directly and checks the comparisons.

```js
const n=(l,c=[])=>({l,c});
const U=n(1,[n(2,[n(1,[n(3,[n(1)])]),n(3,[n(2,[n(1)])])]),n(3,[n(1,[n(2)])])]);
const V=n(1,[U.c[0]]);
function build(o,live){
 let kids=[];const m=o.length;
 if(m<3)kids.push(...build([m+1,...o],[...live,m+1]),...build([...o,m+1],[...live,m+1]));
 if(m-live.length<2)for(const j of live)if(m<3||live.length>1)kids.push(...build(o,live.filter(x=>x!==j)));
 return live.length?[n(o.find(x=>live.includes(x)),kids)]:kids;
}
const T=build([1],[1])[0], flat=t=>[t,...t.c.flatMap(flat)];
function red(S,T,P={}){
 function r(s,t,p){
  if(t.l in p&&p[t.l]!==s.l)return false;
  const q={...p,[t.l]:s.l};
  return s.c.every(c=>flat(t).some(w=>r(c,w,q)));
 }
 return flat(T).some(t=>r(S,t,P));
}
const strong=(s,t)=>[1,2,3].some(a=>[1,2,3].some(b=>[1,2,3].some(c=>red(s,t,{1:a,2:b,3:c}))));
const chain=a=>a.reduceRight((c,l)=>n(l,c?[c]:[]),null);
console.log([T,U,V].map(t=>flat(t).length),flat(T).filter(t=>!t.c.length).length);
console.log(red(T,U,{1:1,2:2,3:3}),red(U,T,{1:1,2:2,3:3}),red(T,V),red(V,T),strong(U,V),strong(V,U));
for(const a of [[1,2,3,2,1],[1,2,1,2,1],[1,2,3,4,5],[1,2,3,4],[1,2,3]])console.log(a,red(T,chain(a)),red(chain(a),T));
```

Executed results: sizes 97,11,8 and 60 leaves for T; true,true,true,true,false,true for the six comparisons; chain ordinary forward/reverse pairs (false,true),(false,true),(true,false),(false,false),(false,true). The checker verifies finite presentations, not the general differential compiler or global minimality of node counts.

**Prior art.** Peter Hertling, *Topologische Komplexitätsgrade von Funktionen mit endlichem Bild* (1993), [primary report](https://ub-deposit.fernuni-hagen.de/servlets/MCRFileNodeServlet/mir_derivate_00001350/Hertling_Komplexitaetsgrade_1993.pdf), Definitions 3.3–3.5, Theorem 3.8 and Lemma 4.2 develop ancestor maps and decoder consistency for finite labeled trees. See also [Hertling 2020](https://doi.org/10.3233/COM-190255). The comparison lemma is an effective specialization of established machinery, not a new abstract degree theory. The concrete arithmetic realization and its exact finite representatives are the scoped objects of investigation. No global minimality, canonical 2020 forest identity or originality claim; access to full 2020 text remains unresolved.

# Totalizing jumps of meets with a finite constant mass problem

2026-12-17 | LRA-DISC-B08-JUMPMEET88. The singleton case has been independently reconstructed internally; the finite-set extension below is a new internally derived proof candidate awaiting adversarial review. No external refereeing or verified priority.

## Statement

Work on Baire space B = N^N with identity representation, computable functionals, and ordinary Weihrauch reducibility. For a nonempty finite set A of reals, write f_A(x)=A on all B. Let g be a partial multivalued problem with a computable input y0 in its domain. Assume:

1. f_A is not Weihrauch-reducible to g.
2. There exists a in A such that no b in g(y0) is Turing-reducible to a.

Then J(f_A meet g) <_W J(f_A) meet J(g), where J is the totalizing jump of Andrews et al.

In particular, for any nonempty set C of reals and nonempty finite A, J(f_A meet f_C) is equivalent to J(f_A) meet J(f_C) if and only if f_A and f_C are comparable. Neither A nor C is required to have a computable enumeration. The reductions in this proof may use finitely many natural-number constants and indices, but no noncomputable oracle as a parameter.

## Definitions and proof

J(h)(e,i,p) is called valid if the query Phi_e(p) is total and in dom(h) and Phi_i(p,q) is total for every answer q to that query. For valid instances its answer set consists of those postprocessor values; otherwise it is all B. The meet takes a pair of inputs and permits either answer with its branch tag. Fix standard computable encodings of tuples and tags.

Choose a in A minimal in the Turing preorder among the members below a witness in assumption 2. This is possible by finiteness. Assumption 2 still holds for a, and every q in A with q <=_T a satisfies q ==_T a. No member of A is computable (else f_A <=_W g), and no member of g(y0) is computable.

Suppose computable K,H witness J(f_A) meet J(g) <=_W J(f_A meet g). By totality of the target's two jump problems, K must give a total encoded input for every source pair. H need only be defined and correct on permitted answers.

Fix an index e for a constant computable f_A query and a fixed valid J(g) input V querying y0 and returning its answer unchanged. Choose a universal padded postprocessor i as follows. At even coordinate 2j return q(j). At odd coordinate n, if p(0),...,p(n) are zero return 0. Otherwise read the first nonzero p(j)=d+1 and execute coordinate program d on (p,q,n). All of this defines a partial computable functional. Let X(p)=((e,i,p),V). At p=0^N the first target side returns the even-coordinate coding of a member of A with zero odd coordinates; the second returns a member of g(y0).

1. At X(0^N), K is valid, since an invalid instance permits a computable answer and H would compute a target solution, impossible. Its inner query consists of computable u and v in the domains of f_A and g. For every b in g(v), applying the valid inner postprocessor to the tagged answer (1,b) gives an allowed response z_b. If H(X(0^N),z_b) always had tag 0, decoding even coordinates would yield a uniform reduction f_A <=_W g (query v and ignore the actual input). Thus some b yields tag 1.

2. The tag computation for that response uses finitely many input and response coordinates. Choose an odd k large enough so that tag 1 persists for p beginning with k zeros and for responses extending a fixed finite prefix of z_b. Pick a computable extension z* of that prefix. For every computable p in this cylinder K(X(p)) must be valid: if not, z* is an allowed response, and H(X(p),z*) must be total with tag 1, yielding a computable solution to g(y0). This argument uses no assumption about H on disallowed responses.

3. For every computable p in the cylinder, write K(X(p))=(E_p,I_p,r_p). Validity means that w_p=Phi_(I_p)(r_p,(0,a)) is an allowed response, independent of the inner f_A query. H(X(p),w_p) is computable from a and cannot have tag 1 by assumption 2. Write its tag-0 payload R(p,a).

4. Since A is finite, choose distinct finite prefixes distinguishing its distinct members. For every q in A with q <=_T a fix an oracle index computing a from q. These are finitely many indices, and the distinguishing prefixes and indices can be hardcoded in a computable coordinate program d. On odd coordinates n != k, d returns 0. At n=k, it checks the finite prefix of q: if q is one of the members <=_T a, use the corresponding index to compute a and return R(p,a)(k)+1 via the simulations of K, the inner postprocessor and H in step 3. Otherwise return 0. This program need not be total on arbitrary p,q. It is total on the required coordinates for q in A and computable p in the cylinder. No test of Turing reducibility at runtime is being assumed.

5. Set p*=0^k (d+1) 0^N. This computable input lies in the cylinder, so all step 3 simulations converge. The first target jump instance is valid, since its postprocessor is total for every q in A: even coordinates encode q, odd coordinates before k are zero, and later odd coordinates use d. But R(p*,a) cannot equal ANY of these answers. For q <=_T a it differs at coordinate k. For q not <=_T a the even-coordinate decoding of that answer is q, so the answer cannot be computed from a, whereas R(p*,a) can. The legitimate response w_(p*) thus forces H to return an invalid tag-0 answer, a contradiction.

There is no circular totality assumption: K,H are assumed correct for all pairs of inputs to the total jump problems, regardless of whether their encoded postprocessors converge; step 2 forces validity before the program d is chosen. The upper inequality is monotonicity of J and the meet property, as in the cited paper. This proves strictness.

## Constant mass problems: exact corollary

For finite A and arbitrary nonempty C, f_C <=_W f_A if and only if for each a in A there exists c in C with c <=_T a. Necessity follows by evaluating a reduction on a computable input. Sufficiency follows by distinguishing the finitely many a via finite prefixes and hardcoding one oracle index for each. Thus if f_A,f_C are incomparable, assumptions 1 and 2 hold with g=f_C and y0=0^N, giving strictness. For comparable degrees, monotonicity immediately gives equality. This settles the comparability criterion in this class, including finite versus infinite constant mass problems.

## Antecedents and limits

U. Andrews, S. Lempp, A. Marcone, J. S. Miller, M. Valenti, A jump operator on the Weihrauch degrees, Computability 14 (2025), 73–94, https://doi.org/10.1177/22113568241309768 ; arXiv v2, 28 Oct 2024, https://arxiv.org/html/2402.13163v2 . Definition 3.1 defines J. Proposition 3.31 (published Proposition 3.19) shows strictness for identity problems on incomparable Turing-degree domains: the obstruction there is the lack of a valid inner query on inputs computing only one domain. Here all constant problems have computable inputs. The finite-prefix validity argument and diagonal against a finite set of potential outputs are the proposed delta; diagonal techniques in the source, including its order-reflection proof, are antecedent and not claimed new. Section 6, published Question 6.4, asks whether any incomparable degrees satisfy meet equality.

Related: Brattka and Gherardi, Completion of Choice, https://arxiv.org/abs/1910.13186 ; Brattka and Pauly, On the algebraic structure of Weihrauch degrees, https://doi.org/10.23638/LMCS-14(4:4)2018 . These use related but distinct operators; coverage is not a comprehensive theorem-level audit. No claim of priority follows from a negative search.

The finite-set hypothesis is used both to select a minimal Turing degree and to choose finite prefixes and uniform oracle programs. Neither extends automatically to infinite A. This does not resolve the full open question, nor the strong Weihrauch lattice. A concrete falsifier is a valid reverse reduction for incomparable constant problems with one finite output set, or a defect in the finite-prefix/padded-program proof. Independent review of the finite extension and equivalent formulations in the Medvedev embedding remains necessary.

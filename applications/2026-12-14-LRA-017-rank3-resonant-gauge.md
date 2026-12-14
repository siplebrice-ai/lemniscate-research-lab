# Rank-three resonant gauge fixture
2026-12-14 | LRA-017b | Algebraic proof reconstructed; executable finite regression reported, source readback verified but not independently executed in this audit.

Let K=Q((t))((u))((v)), D=partial_t+t^(-2)u partial_u+t^(-3)v partial_v. Write w=v/u (the coefficient of w^j is the former v^j coefficient times u^j). Define phi=u/t+w/t^2 and G=exp(phi), with formal coefficients G_(j,k)=t^(-2j-k)/(j! k!) in w^j u^k for j,k>=0. The inverse uses alternating signs. Set L=D+D(phi)=G^(-1) D G. Explicitly D(phi)=u(t^(-3)-t^(-2))+w(t^(-5)-t^(-4)-2t^(-3)).

In these coordinates D acts on block (j,k) as partial_t+(k-j)t^(-2)+jt^(-3). For j nonzero the leading pole is order 3, for j=0,k nonzero order 2. Both blocks are invertible by forward recurrence; the zero block is ordinary differentiation, with constant kernel and one residue obstruction. Thus C(f)=[w^0 u^0 t^(-1)]Gf, S(c)=c G^(-1)t^(-1), K_0=G^(-1). Choose R=G^(-1) D_projected^(-1) G, integrating with constant zero in the zero block. Then LR=Id-SC, CS=Id, LK_0=0, kernel dimension and cokernel dimension both one. The algebra works throughout the field; the executable fixture below restricts to j,k>=0.

In the nonnegative sector, write F=Gf and y=GX. For j>0, y_(j,k,h)=(F_(j,k,h-3)-(k-j)y_(j,k,h-1)-(h-2)y_(j,k,h-2))/j. For j=0,k>0, y_(0,k,h)=(F_(0,k,h-2)-(h-1)y_(0,k,h-1))/k. For zero block, y_h=F_(0,0,h-1)/h when h!=0, and y_0=0. Set p(j,k)=3,2,1 in these respective cases. Given local lower bounds b(a,b) of f, a lower bound for F_(j,k) is min_(a<=j,b<=k) {bound_f(a,b)-2(j-a)-(k-b)}. The solution block starts at that bound plus p(j,k), using the chosen zero integration constant.

For targets j<=J,k<=K,h<=H (H>=0), inversion of the gauge requires y_(a,b) through H+2(J-a)+(K-b); the recurrence needs F through that endpoint minus p(a,b). Since p is nondecreasing on this sector, convolution with G gives the sufficient f precision U_(c,d)=H+2(J-c)+(K-d)-p(c,d). This includes the zero-mode residue. A direct residual uses
(LX)_(j,k,h)=(h+1)x_(j,k,h+1)+(k-j)x_(j,k,h+2)+j x_(j,k,h+3)+x_(j,k-1,h+3)-x_(j,k-1,h+2)+x_(j-1,k,h+5)-x_(j-1,k,h+4)-2x_(j-1,k,h+3).
Use H=T+5 for residual through T.

[Executable standard-library Python fixture](../experiments/2026-12-14-LRA-017-rank3-resonant.py). Reported 25,344 exact assertions, including independent projected residual, homogeneous residual, overlapping precision windows and manufactured solutions. The tests use infinite nonrectangular inner bounds and finite manufactured inputs. They do not prove the algebraic theorem or a general rank-three solver. This is a special gauge-conjugate family using classical integrating-factor methods, not a claim of novel general integration theory.

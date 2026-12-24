# B = 3 premium limit at one-round delay: proof

Status: **the conjecture is PROVED** on an explicit interval. For $\alpha\le1/4$ the interval is sharp: the formula fails just above it. Write $g=(1-2e)^2$ and

$$r^\ast(g)=\frac{\sqrt{1+6g+g^2}-1-g}{2g},\qquad\text{the positive root of } g r^2+(1+g)r-1=0 .$$

For $0<r\le r^\ast(g)$ and $\alpha\le 1/2$ we have $\lim_T\rho_\Gamma(T)=(1-r)/(2(2+r))$. Above $r^\ast$ the limit switches to a second closed form, which is also proved:

$$\lim_T\rho_\Gamma(T)=\frac{gr}{3+gr}\qquad\text{for } r^\ast(g)\le r\le r_A(g),\ \alpha\le 1/4 .$$

Here $r_A(g)$ is the positive root of $(2+g)r^2+(1+g)r-3=0$. Values of $r^\ast$:

| $e$ | 0.05 | 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.40 |
|---|---|---|---|---|---|---|---|
| $r^\ast$ | 0.45844 | **0.50875** | 0.56585 | **0.63017** | 0.70156 | 0.77848 | 0.92839 |
| $r_A$ | 0.76022 | 0.79973 | 0.83849 | 0.87557 | 0.90986 | 0.94020 | 0.98428 |

The paper's chains at $e=1/10$ fall in these ranges:
- $\eta=2/3$ ($r=1/3$) and $\eta=3/4$ ($r=1/2<0.50875$) are inside the first branch.
- $\eta=9/10$ ($r=0.8$) lies just above $r_A(0.64)=0.79973$, so neither branch covers it.

The method is a ratio recursion that holds for every $B$. It is the natural generalisation of the proof of Theorem 3(2) (Lemmas M3 and M43), and it reproduces Theorem 3(1) and 3(2) as special cases (Section 7).

Scripts are in `scripts/paper4_continuation/rbdp/review/b3_proof/` (not committed):
- `slope.py`: the recursion.
- `cmp_solver.py`: check against the dense RB-DP solver.
- `exact_check.py`: Fraction arithmetic.
- `verify.py`: grids, the Φ checks and the threshold.
- `trace.py`: plan structure.

Labels: **[P]** = PROVED here; **[N]** = CHECKED NUMERICALLY; **[C]** = CONJECTURED.

---

## 0. Setting and notation

The setting is as follows:
- $d=1$, $c=k=0$, $q=1/2$.
- Symmetric chain $\eta_{01}=\eta_{10}=\eta\in(1/2,1)$, with $\rho=1-2\eta=-r$ and $r\in(0,1)$.
- Prior $1/2$, emissions $(e,1-e)$, $a=1-2e$, $g=a^2$.
- Spin $X_t\in\{\pm1\}$ with $\mathbb E[X_{t+1}\mid X_t]=\rho X_t$, and $\mathbb P(Y_t=1\mid X_t)=(1+aX_t)/2$.
- A label value $y$ is written as the sign $s=2y-1$. The value that the null can force ($p=0$) is $s=-1$, i.e. $y=0$.
- The gain from deploying the challenger at $t$ is $w_t=2q_t-1=a\,\mathbb E[X_t\mid\text{released labels}]$.

As in the paper, $u=gr/(1-r^2)$ and $v_1=gr/(2(1-r))=\tfrac{1+r}{2}u$. Put $c_e=1/(1-r^2)$ and $c_o=r/(1-r^2)$, so $c_e gr=u$ and $c_o gr=ru$.

**Unnormalised state [P].** Take a public history $h$ with released labels $(u_i,s_i)_{i\le n}$. Define

$$D(h)=\mathbb E\prod_i(1+as_iX_{u_i}),\qquad m_t(h)=a\,\mathbb E\Big[X_t\prod_i(1+as_iX_{u_i})\Big].$$

Then:
- $\mathbb P_A(\text{labels})=2^{-n}D(h)$ and $\mathbb P_{\rm IID}(\text{labels})=2^{-n}$.
- $D(h)\,w_t=m_t(h)$.
- By the Markov property, $m_{t+1}=\rho\,m_t$ while no new label is released.
- A query at $t$ with sign $s$ maps the state $z=(D,m)$ at time $t$ to the child $z_s=(D+s\,m,\ \rho(m+gsD))$ at time $t+1$, using $X_t^2=1$.
- $D(hs)=2\,\mathbb P_A(s\mid h)\,D(h)$, so $\mathbb P_A(s\mid h)\,D(h)=\tfrac12D(hs)$.

Expected alternative quantities, multiplied by $D$, are therefore positively homogeneous in $z$ and average with weights $\tfrac12,\tfrac12$ over label values. The root is $z_\varnothing=(1,0)$. It is invariant under waiting, so the start time does not matter at $T=\infty$. The normalised gain is $x=m/D\in[-a,a]$.

**Free value.** $F_k(z,t)$ is the largest unnormalised gain from $t$ to $T$ for a promoted learner with $k$ free labels. With $c=k=0$ the learner plays $a_s=\mathbf 1\{w_s>0\}$, so

$$F_k(z,t)=m_t^+ +\max\Big\{F_k(\rho z,t+1),\ \mathbf 1_{k\ge1}\tfrac12\textstyle\sum_sF_{k-1}(z_s,t+1)\Big\},\qquad F\equiv0\text{ for }t>T .$$

Here $\rho z:=(D,\rho m)$. Using $m_t^+$ in the promotion round is an upper bound on the actual $m_t$; equality holds whenever $m_t\ge0$.

## 1. The ratio recursion (all $B$, all $T$)

**Lemma 1 (supersolution principle) [P].** Let $X\in\{\mathrm A,\mathrm I\}$ denote the adaptive or the i.i.d. class. Let $Q^{\rm A}(\sigma_-,\sigma_+)=\max\{\sigma_+,\tfrac12(\sigma_-+\sigma_+)\}$ and $Q^{\rm I}(\sigma_-,\sigma_+)=\max\{\sigma_-,\sigma_+\}$. Suppose functions $\Phi_k\ge0$ on the states reachable with $k$ labels left satisfy, at each such state $z$:
1. $\Phi_k(z)\ge F_k(z,t)$;
2. $\Phi_k(z)\ge\Phi_k(\rho z)$;
3. $\Phi_k(z)\ge Q^X(\Phi_{k-1}(z_-),\Phi_{k-1}(z_+))$ for $k\ge1$.

Then every strategy $\sigma$ has $\mathrm{gain}(\sigma)\le\Phi_B(z_\varnothing)\,R_X(\sigma)$, so $\mathrm{VOI}_X(T)\le\alpha\,\Phi_B(z_\varnothing)$ for every $T$.

*Proof.* By Kuhn's theorem, take $\sigma$ behavioural with fresh private coins. At an unpromoted public history $h$ (time $t$, state $z$, $n$ labels left), let:
- $\pi$ be the probability of promoting at $t$;
- $\kappa$ be the probability of querying at $t$, given no promotion;
- $G(h)=D(h)\,\mathbb E_A[\text{gain from }t\mid h]$.

Pre-promotion rounds have gain 0 because $c=0$, and a promoted continuation earns at most $F_n(z,t)$. By the state algebra,

$$G(h)\le\pi F_n+(1-\pi)\big[(1-\kappa)G(h\varnothing)+\kappa\,\tfrac12(G(h-)+G(h+))\big].$$

By Lemma `lem:risk` of the paper (valid at $d=1$),

$$R(h)=\pi+(1-\pi)\big[(1-\kappa)R(h\varnothing)+\kappa\,m_X(R(h-),R(h+))\big],$$

with $m_{\rm A}(a,b)=\max\{a,\tfrac{a+b}2\}$ and $m_{\rm I}(a,b)=\tfrac{a+b}2$.

Backward induction in $t$ gives $G(h)\le\Phi_n(z)R(h)$. At $t>T$ both sides are 0. The promote and wait terms follow from (1) and (2). For the query term, the induction gives $\tfrac12(G_-+G_+)\le\tfrac12(\sigma_-R_-+\sigma_+R_+)$ with $\sigma_\pm=\Phi_{n-1}(z_\pm)\ge0$. Then $\tfrac12(\sigma_-R_-+\sigma_+R_+)\le Q^X(\sigma_-,\sigma_+)\,m_X(R_-,R_+)$:
- **i.i.d. case:** this is immediate.
- **Adaptive case, $R_+\ge R_-$:** the left side is a convex combination with weight at least ½ on $\sigma_+$.
- **Adaptive case, $R_+<R_-$:** the left side is at most $\tfrac12(\sigma_-+\sigma_+)R_-$.

This is the inequality from Lemma M43, done one node at a time. At the root $G=\mathrm{gain}(\sigma)$, and feasibility gives $R\le\alpha$. ∎

Taking $\Phi=\Sigma^X$, the least solution of the three conditions with equality (computed by `slope.py`), gives the best bound. **[N]** In fact $\mathrm{VOI}_X/\alpha=\Sigma^X_B(z_\varnothing)$ whenever $\alpha$ is at most the risk of the maximising ray. That risk is 1 for the adaptive side and ½ for the i.i.d. side below $r^\ast$, but only ¼ above $r^\ast$. Otherwise, e.g. for $\alpha\in(1/4,1/2]$ with $r>r^\ast$, $\mathrm{VOI}_I/\alpha<\Sigma^I$, because the recursion is a ratio supremum with no cap on risk. Every solver cell below satisfies the condition. The recursion agrees with the dense RB-DP solver (`solver_policy`, lattice mode) to a relative $1.2\times10^{-13}$ on 10 cells: $B\in\{2,3\}$, $T=24$, $(r,e,\alpha)\in\{(.5,.1,.1),(.6,.1,.1),(.3,.2,.1),(.8,.1,.05),(.2,.1,.3)\}$, both modes (`cmp_solver.py`). Only the upper bound of Lemma 1 and the explicit plans of Lemma 5 are used in the proofs below.

## 2. A free label is worth at most $v_1D$

**Lemma 2 [P].** At $T=\infty$, let $F_0(z)=c_em^++c_om^-$ be the label-free value of state $z$, where $m^-=\max(-m,0)$. Then:

(a) For a query at the current time,
$$\tfrac12\sum_sF_0(z_s)=F_0(z)-m^++\frac{v_1}{g}(gD-|m|)^+ .$$

(b) $F_k(z,t)\le\Phi_k(z):=F_0(z)+k\,v_1D$ for every $T$, $t$ and $k$. Also $\sup_{T,\text{schedules}}F_k(z)=\Phi_k(z)$, approached by spacing the labels far apart.

*Proof.* (a) Take an offset $l\ge1$ and per-step weight $\rho^l$. Then $\tfrac12\sum_s(\rho^l(m+sgD))^+-(\rho^lm)^+=\tfrac12r^l(gD-|m|)^+$:
- If $|m|\ge gD$, both summands have the sign of $\rho^lm$ and the difference is 0.
- Otherwise exactly one summand is positive.

Summing over $l\ge1$ gives the factor $r/(2(1-r))=v_1/g$.

(b) $\Phi$ satisfies the free recursion as a supersolution:
- For waiting, $F_0(z)=m^++F_0(\rho z)$.
- For querying, (a) gives $m^++\tfrac12\sum_s\Phi_{k-1}(z_s)\le F_0(z)+v_1D+(k-1)v_1\cdot\tfrac12\sum_sD_s=\Phi_k(z)$, because $\tfrac12\sum_sD_s=D$.

Backward induction from $t>T$, where $F=0\le\Phi$, proves the bound. For the supremum, wait $L$ steps before each query: $|m|$ shrinks by $r^L$, so each label adds $v_1D_{\text{current}}(1-O(r^L))$, and $\tfrac12\sum D_s=D$ again. ∎

**[N]** `verify.py phi` with $T=22$, $e\in\{.1,.2\}$, $r\in\{.2,.5,.6,.7,.75,.8,.9\}$ finds $\max(F_k-\Phi_k)<0$ at every reachable state.

## 3. Adaptive side

**Lemma 3 [P].** With $\Phi_k=F_0+kv_1D$, condition (3) of Lemma 1 for $X=\mathrm A$ holds:
- for $k=1$ at every state;
- for $k=2$ at every state reachable after one label, if and only if $(2+g)r^2+(1+g)r\le3$, i.e. $r\le r_A(g)$;
- for $k=3$ at the root.

Hence $\mathrm{VOI}_A(T)\le3v_1\alpha$ for every $T$ when $r\le r_A(g)$.

*Proof.* Write the state as $(D,xD)$.

*Average term (any $k$, any state).* By Lemma 2(a), $\tfrac12\sum_s\Phi_{k-1}(z_s)\le F_0(z)+v_1D+(k-1)v_1D=\Phi_k(z)$.

*Unforced term.* We need $\Phi_{k-1}(z_+)\le\Phi_k(z)$, with $D_+=D(1+x)$ and $m(z_+)=-rD(x+g)$. After dividing by $D$, the cases are:
- $x\ge0$: $m(z_+)<0$, so $F_0(z_+)=ruD(1+x/g)$, and $F_0(z)=uxD/(gr)$. The condition becomes
$$h_k(x):=(v_1-ru)+x\Big[\frac{u}{gr}-\frac{ru}{g}-(k-1)v_1\Big]\ge0 .$$
- $-g<x<0$: the condition is $ru(1-|x|/g)-(k-1)v_1|x|\le u|x|/g+v_1$. This holds because $ru\le v_1$.
- $x\le-g$: here $F_0(z_+)=uD(|x|-g)/g\le F_0(z)=uD|x|/g$, so the condition holds.

Now $v_1-ru=u(1-r)/2>0$, so $h_k(0)>0$. The three values of $k$ then go as follows:
- $k=1$: the bracket is $u(1-r^2)/(gr)>0$, so $h_1>0$ for all $x\ge0$.
- $k=3$: only the root is reachable with three labels left, and there $x=0$.
- $k=2$: the reachable states are $x=gs\rho^j$ with $j\ge1$, so the positive ones lie in $(0,gr]$. Since $h_2$ is linear, it suffices that $h_2(gr)=\tfrac u2[3-(1+g)r-(2+g)r^2]\ge0$.

Conditions (1) and (2) of Lemma 1 come from Lemma 2(b) and from $F_0(\rho z)\le F_0(z)$. At the root $\Phi_3=3v_1$. ∎

**Sharpness [P].** Let $r>r_A$ and $\alpha\le1/2$. Note that $h_k(x)=[\Phi_k(z)-\Phi_{k-1}(z_+)]/D$. In branch $Y_1=0$ ($D=1$, $x=gr$), a second query at time 2 gives the unforced child the value $\Phi_1(z_{-+})=\Phi_2(z_-)-h_2(gr)$. This exceeds $\Phi_2(z_-)=u+2v_1$, and it is attained as a supremum by Lemma 2(b). Pair it with the risk-½ ray "promote only if $Y_2=1$" in branch $-$ and with "always promote" at mass ½ in branch $+$. The root ratio is then $\tfrac12(\sigma_-+\sigma_+)>3v_1$. So the adaptive limit exceeds $3v_1$ when $r>r_A$.

**[N]** This is visible in `grid_T50.txt`: $\Sigma^A/3v_1=1.032$ at $e=.05$, $r=.8$ ($r_A=.760$), and $1.009$ at $e=.1$, $r=.9$ ($r_A=.800$). Inside $(0,r_A)$ the ratio is at most 1.

## 4. i.i.d. side

Take $\Psi_k(z)$ to be the supremum of $\Phi_{k-n}$ over states reachable from $z$ by $n\le k$ queries and any waiting. Conditions (1)–(3) of Lemma 1 with $Q^{\rm I}$ hold by construction. So $\mathrm{VOI}_I\le\alpha\Psi_3(z_\varnothing)$, and $\Psi_3(z_\varnothing)$ is the maximum over promotion cylinders with $n=0,\dots,3$ released labels.

Waiting after the last release only lowers $F_0$ and leaves $D$ unchanged, so it is enough to evaluate each cylinder at its last release.

**Lemma 4 [P].** Set $V_2^\ast:=u(1+r)+v_1(1+gr)=\tfrac{(1+r)(3+gr)}2u$. For every $r\in(0,1)$,
$$\Psi_3(z_\varnothing)=\max\{(2+r)u,\ V_2^\ast\} .$$
The first term is the larger exactly when $r\le r^\ast(g)$.

*Proof.* The cylinders by number of released labels $n$:
- **$n=0$:** $\Phi_3=3v_1=\tfrac32(1+r)u\le(2+r)u$.
- **$n=1$:** the state after one label is $(1,-rgs)$. For $s=-1$, $\Phi_2=u+2v_1=(2+r)u$; for $s=+1$, $\Phi_2=ru+2v_1$, which is smaller.
- **$n=2$:** take labels $s_1$, then $s_2$ after a gap $\delta\ge1$, and put $\varepsilon=s_1s_2\rho^\delta\in[-r,r]$. Then $D_2=1+g\varepsilon$ and $m_2=g\rho s_2(1+\varepsilon)$. So $\Phi_1=u(1+\varepsilon)+v_1(1+g\varepsilon)$ for $s_2=-1$, and $ru(1+\varepsilon)+v_1(1+g\varepsilon)$ for $s_2=+1$. Both increase in $\varepsilon$, and $\varepsilon=r$ is attained by $(s_1,s_2,\delta)=(+1,-1,1)$, giving the maximum $V_2^\ast$.
- **$n=3$:** $\Phi_0=F_0\le c_e|m_3|$, with $|m_3|\le r(|m_2|+gD_2)\le gr\,(1+r+r^2+gr)$. So $\Phi_0\le u(1+r+r^2+gr)$. The bound is termwise (absolute values), so it needs no sign argument and holds for every $r$; attainment is not claimed. (Erratum: an earlier version said the bound is attained by an adjacent cylinder, and in the paper by the labels $(+1,+1,-1)$ with spin mean at most $gr$ after two labels; after adjacent labels $(+1,-1)$ the ratio $m/D=gr(1+r)/(1+gr)$ can exceed $g$ for large $r$.) It is at most $V_2^\ast$ for all $r\in[0,1]$, because the difference times 2 is $(2-g)r^2-(1-g)r-1$, a convex quadratic that is $-1$ at $0$ and $0$ at $1$.

Finally, $V_2^\ast\le(2+r)u\iff(1+r)(3+gr)\le4+2r\iff gr^2+(1+g)r\le1$. ∎

## 5. Lower-bound plans

**Lemma 5 [P].** Let $L\to\infty$ and $T-3L\to\infty$.
- **(a)** "Promote at 1, query at $1$, $1+L$, $1+2L$, play $\mathbf 1\{w>0\}$." Risk 1 under every null; ratio $\to3v_1$.
- **(b)** "Query at 1; if $Y_1=0$ promote at 2, query at $1+L$, $1+2L$." i.i.d. risk ½; ratio $\to u+2v_1=(2+r)u$.
- **(c)** "Query at 1 and 2; promote at 3 iff $(Y_1,Y_2)=(1,0)$, query at $2+L$." i.i.d. risk ¼; ratio $\to V_2^\ast$.

Mixing with never-promote at probability $\alpha/\text{risk}$ is feasible when $\alpha\le$ risk. It gives $\mathrm{VOI}\ge\alpha\cdot\text{ratio}(T)$.

*Proof.* The ratios are the explicit sums of Lemma 2(b) along these schedules. Truncation at $T$ drops only positive parts whose total is $O(r^{L}+r^{T-3L})$. ∎

## 6. Theorem

**Theorem (B=3, $d=1$, $c=k=0$, $q=1/2$, symmetric chain, $e<1/2$) [P].**

1. For every $T$: if $r\le r_A(g)$, then $\mathrm{VOI}_A(T)\le3v_1\alpha$. For all $r$, $\mathrm{VOI}_I(T)\le\alpha\max\{(2+r)u,V_2^\ast\}$.
2. If $0<r\le r^\ast(g)$ and $\alpha\le\tfrac12$:
$$\lim_T\rho_\Gamma(T)=1-\frac{3v_1}{(2+r)u}=\frac{1-r}{2(2+r)} .$$
This does not depend on $\alpha$ or $e$; only the interval depends on $e$.
3. If $r^\ast(g)\le r\le r_A(g)$ and $\alpha\le\tfrac14$:
$$\lim_T\rho_\Gamma(T)=1-\frac{3v_1}{V_2^\ast}=\frac{gr}{3+gr} .$$
The two formulas agree at $r=r^\ast$.
4. If $r^\ast(g)<r\le r_A(g)$ and $\alpha\le1/4$, the limit of part 2 fails: $\lim\rho_\Gamma=gr/(3+gr)>(1-r)/(2(2+r))$. For $r>r_A$ no comparison is proved.

*Proof.* Use $\rho_\Gamma=1-\mathrm{VOI}_A/\mathrm{VOI}_I$:
- Part 1 is Lemmas 1, 3 and 4.
- For part 2, Lemma 5(a),(b) give matching lower bounds. Part (b) needs $\alpha\le1/2$.
- For part 3, Lemma 5(a),(c) give the lower bounds. Part (c) needs $\alpha\le1/4$.
- Part 4 is part 3 together with the fact that $(1-r)(3+gr)<gr(4+2r)$ is equivalent to $gr^2+(1+g)r>1$. ∎

Structure of the optimal plans [N]:
- **i.i.d., below $r^\ast$:** query at 1, promote at 2 iff $Y_1=0$; all risk is on the forceable branch.
- **Adaptive:** query at 1 and promote at 2 on both branches, so the event is constant (risk 1, mixed at $\alpha$).
- **i.i.d., above $r^\ast$:** the cylinder $\{Y_1=1,Y_2=0\}$ at adjacent times.

The free labels sit at about $T/3$ and $2T/3$ ($T=60$: times 20–21 and 40–41; `trace.py`). In exact Fraction arithmetic (`exact_check.py`, $T=30$), $\Sigma^I=F_2(z_-)$ and $\Sigma^A=\tfrac12(F_2(z_-)+F_2(z_+))$ hold *exactly* for $r\in\{1/10,1/3,1/2\}$ and $(r,e)=(3/5,1/5)$. Both bounds of part 1 hold exactly at $T=14,30$.

## 7. Numerical checks [N]

- **Threshold.** A bisection on the recursion at $T=60$ shows $\Sigma^I-F_2(z_-)$ turning positive between $r=.50675$ and $.51075$ at $e=.1$ (predicted $r^\ast=.50875$). At $e=.2$ the change is between $.62817$ and $.63217$ (predicted $.63017$).
- **Grid** (`grid_T50.txt`, $e\in\{.05,.1,.2,.3\}$). The kink in $\Sigma^I/((2+r)u)$ is at $r^\ast$ in every row. $\Sigma^I/\max((2+r)u,V_2^\ast)\ge0.9998$ for $r\le0.7$; the gap at larger $r$ is truncation.
- **Against `b3_limit_scan_v1.txt` ($T=150$).**
  - Part 2 matches the scan's 18 points with $r\le .5$, and also $e=.2$ at $r=.55,.6$.
  - Part 3 predicts 0.10501, 0.11348, 0.12178, 0.12993 at $e=.1$, $r=.55,.6,.65,.7$, and 0.07236, 0.07749 at $e=.2$, $r=.65,.7$. All agree with the scan to 5 digits.
  - At $e=.2$, $r=.8$ the prediction is 0.08759 against the scan's 0.08764. The finite-$T$ error is from above, consistent with the $T=50$ grid.
  - At $e=.1$, $r=.8$ we have $r>r_A=.7997$, which is outside both branches. The scan gives 0.14568, below $gr/(3+gr)=0.14579$, consistent with the sharpness result of Section 3.
- **Theorem 3(1) and (2) recovered.** With the same $\Phi$, $B=2$ needs only the $k=1$ step (all $r$) and the root. On the i.i.d. side, the $n=2$ cylinders give $F_0\le u(1+r)\le\tfrac{3+r}2u$. So $\lim\rho=(1-r)/(3+r)$ for every $r\in(0,1)$ **[P]**, as in the paper. $B=1$ is immediate.

## 8. What is not proved

- **$\alpha\in(1/4,1/2]$ with $r>r^\ast$.** Ray (c) cannot be used at full weight, and the i.i.d. optimum is then a mixture of rays; it is not computed here.
- **$r>r_A(g)$.** This includes the paper's $\eta=9/10$, $e=1/10$ cell ($r=.8$ against $r_A=.79973$). Only the strict inequality $\lim\mathrm{VOI}_A/\alpha>3v_1$ is proved.
- **Finite-$T$ behaviour.** The observation that $\rho(T)$ is constant from $T\approx50$ is not addressed; only uniform bounds and limits are.
- **General $B$ [C].** The same $\Phi_k=F_0+kv_1D$ suggests $\lim\rho_B=(1-r)/(2+(B-1)(1+r))$ for small $r$. At $r=1/3$, $e=.1$ this gives 1/9 for $B=4$, matching the paper's table (0.1111). At $B=5$ the $n=2$ i.i.d. cylinder, worth $u(1+r)+(B-2)v_1(1+gr)$, beats $u+(B-1)v_1$ exactly when $2r>(1+r)(1-(B-2)gr)$. That holds at $r=1/3$, $g=.64$, consistent with the table's 0.1135 against 1/11. A heuristic reproduces all six table values at $\eta=2/3$ ($r=1/3$, $e=.1$): assume the adaptive value is $Bv_1$, and take the i.i.d. value as the maximum over $n$ of [best $n$-cylinder $F_0+(B-n)v_1D$], using the cylinders $\{0\}$, $\{1,0\}$ and $\{0,1,0\}$. It gives 1/3, 0.2, 1/7, 1/9, 0.1135 and 0.1404 for $B=1,\dots,6$; at $B=6$ the winner is $\{0,1,0\}$, worth $4.653u$ against $6v_1=4u$. These are hand computations, not solver runs. The general-$B$ adaptive step condition, at depths $k\le B-2$ where $x$ can exceed $gr$, has not been checked.

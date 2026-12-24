# B = 3 premium limit for $\alpha\in(1/4,1/2]$ above $r^\ast$

Status: **PROVED.** For $r^\ast(g)<r\le r_A(g)$ and $\alpha\in(1/4,1/2]$ the limit $\lim_T\rho_\Gamma(T)$ is given in closed form (Theorem below). The i.i.d. optimum is piecewise linear in $\alpha$, and its shape falls into four regimes R1–R4 according to $(r,g)$. The simple guess "plan (c) at full weight plus plan (b) on the rest" is exact only in regime R1. In R2, R3 and R4 the remaining risk is better spent inside the branch $Y_1=0$:
- R2 and R3 use the three-label cylinder $\{0,1,0\}$;
- R3 and R4 use the two-label cylinder $\{Y_1=0,\ \text{skip a round},\ Y_3=0\}$.

This completes the case $r^\ast<r\le r_A$, $\alpha\le1/2$ left open in Section 8 of `B3_PROOF_ATTEMPT.md`.

Setting and notation are those of `B3_PROOF_ATTEMPT.md`:
- $B=3$, $d=1$, $c=k=0$, $q=1/2$, symmetric chain with $\rho=-r$, $g=(1-2e)^2$;
- $u=gr/(1-r^2)$, $v_1=\tfrac{1+r}2u$;
- states $z=(D,m)$, with children $z_s=(D+sm,\ \rho(m+gsD))$ and $\rho z=(D,\rho m)$;
- $F_0(z)=c_em^++c_om^-$ and $\Phi_k=F_0+kv_1D$.

The adaptive side needs nothing new. For $r\le r_A$ and every $\alpha\le1$, $\lim_T\mathrm{VOI}_A=3v_1\alpha$: the upper bound is Lemma 3 there and the lower bound is ray (a).

Labels: **[P]** = PROVED; **[N]** = CHECKED NUMERICALLY; **[C]** = CONJECTURED. Scripts (uncommitted) are in `scripts/paper4_continuation/rbdp/review/b3_proof/`:
- `alpha_gap.py check`: closed forms, regimes, certificate grid and state enumeration;
- `alpha_gap_solver.py T`: comparison with the dense solver.

---

## 1. Lagrangian supersolution [P]

**Lemma 1L.** Fix $\lambda\ge0$. Suppose functions $\Lambda_k\ge0$ satisfy, at every state:
1. $\Lambda_k(z)\ge\Phi_k(z)-\lambda$;
2. $\Lambda_k(z)\ge\Lambda_k(\rho z)$;
3. $\Lambda_k(z)\ge\tfrac12\sum_s\Lambda_{k-1}(z_s)$ for $k\ge1$.

Then for every $T$ and every strategy $\sigma$, $\mathrm{gain}(\sigma)-\lambda R_{\rm I}(\sigma)\le\Lambda_3(z_\varnothing)$. Hence
$$\mathrm{VOI}_I(T;\alpha)\le\lambda\alpha+\Lambda_3(z_\varnothing)\qquad\text{for every }T\text{ and every }\lambda\ge0 .$$

*Proof.* We use the notation of Lemma 1 in `B3_PROOF_ATTEMPT.md`: a behavioural $\sigma$, an unpromoted history $h$ with state $z$ and $n$ labels left, promotion probability $\pi$, query probability $\kappa$, $G(h)=D(h)\,\mathbb E_A[\text{gain}\mid h]$, and $R(h)$ the i.i.d. risk from $h$. That lemma gives
- $G(h)\le\pi F_n+(1-\pi)[(1-\kappa)G(h\varnothing)+\kappa\tfrac12(G(h-)+G(h+))]$;
- $R(h)=\pi+(1-\pi)[(1-\kappa)R(h\varnothing)+\kappa\tfrac12(R(h-)+R(h+))]$.

On the i.i.d. side both recursions average with weights ½, so
$$G-\lambda R\le\pi(F_n-\lambda)+(1-\pi)\big[(1-\kappa)(G-\lambda R)(h\varnothing)+\kappa\tfrac12\textstyle\sum_s(G-\lambda R)(hs)\big].$$

Backward induction from $t>T$, where $G=R=0\le\Lambda$, together with $F_n\le\Phi_n$ (Lemma 2(b) there, valid for every $T$) and conditions 1–3, gives $G(h)-\lambda R(h)\le\Lambda_n(z)$. At the root $R\le\alpha$. ∎

The ratio bound of the earlier Lemma 1 is the special case where $\lambda$ is the maximal ratio. Here $\lambda$ acts as a price on risk.

## 2. Reduction to a finite tree [P]

Define $\hat\Lambda$ recursively:
- $\hat\Lambda_0(z)=\max\{0,F_0(z)-\lambda\}$;
- $\hat\Lambda_k(z)=\max\{0,\ \Phi_k(z)-\lambda,\ Q_{k-1}(z),\ Q_{k-1}(\rho z)\}$, where $Q_{k-1}(z)=\tfrac12\sum_s\hat\Lambda_{k-1}(z_s)$.

So $\hat\Lambda$ allows a query either immediately (gap 1) or after one idle round (gap 2), and nothing longer.

**Lemma 2L.** $\hat\Lambda$ satisfies the conditions of Lemma 1L.

*Proof.* Conditions 1 and 3 hold by definition.

*Convexity.* $F_0$ is convex in $(D,m)$, $\Phi_k$ adds the linear term $kv_1D$, and the maps $z\mapsto z_s$ and $z\mapsto\rho z$ are linear. Max and average preserve convexity, so by induction every $\hat\Lambda_k$ and every $Q_k$ is jointly convex.

*Condition 2.* We have
$$\hat\Lambda_k(\rho z)=\max\{0,\Phi_k(\rho z)-\lambda,Q(\rho z),Q(\rho^2z)\} .$$
- $\Phi_k(\rho z)\le\Phi_k(z)$, because $F_0(D,\rho m)\le F_0(D,m)$.
- $\rho^2z=r\,z+(1-r)\,\rho z$, since $r^2m=r\cdot m+(1-r)(-rm)$ and $D$ is unchanged. Convexity then gives $Q(\rho^2z)\le\max\{Q(z),Q(\rho z)\}$.

So $\hat\Lambda_k(\rho z)\le\hat\Lambda_k(z)$. ∎

**Consequence.** Every orbit point $\rho^jz=(D,(-r)^jm)$ lies on the segment from $z$ to $\rho z$, so longer idle gaps before a pre-promotion query never help. (Free labels after promotion are still spread far apart; that is inside $\Phi$.)

**[N]** Recomputing the full frontier with gaps $1,\dots,40$ gives the same frontier as gaps $\{1,2\}$ to machine precision at four cells (`alpha_gap.py check`).

## 3. Items in closed form [P]

Write $h=(1+r)/2=v_1/u$. Measure all values in units of $u$ and all risks in root units:
- promoting after one label has risk ½;
- promoting after two labels has risk ¼;
- promoting after three labels has risk ⅛.

Item labels:
- The first digit is $Y_1$ and the last digit is the second label.
- A "." means the second query comes after one idle round. Without the dot, the second query is at the adjacent time.
- $P_s=\Phi_2(z_s)/u$ is the value of promoting after $Y_1$.
- $N_w=\Phi_1(w)/u$ is the value of promoting at a two-label node $w$.
- $L_w$ is the best value of promoting after one more label below $w$.

| node $w$ | $(D,\ m/(rg))$ | $N_w$ | $L_w$ |
|---|---|---|---|
| 00 | $(1-rg,\ 1-r)$ | $(1-r)+h(1-gr)$ | $1-gr+r^2-r^3$ |
| 01 | $(1+rg,\ -(1+r))$ | $r(1+r)+h(1+gr)$ | $Z:=1+r+r^2+gr$ |
| 0.0 | $(1+r^2g,\ 1+r^2)$ | $W:=1+r^2+h(1+gr^2)$ | $1+r^2+r^4+gr^2$ |
| 0.1 | $(1-r^2g,\ -(1-r^2))$ | $r(1-r^2)+h(1-gr^2)$ | $1+r-r^3-gr^2$ |
| 10 | $(1+rg,\ 1+r)$ | $V:=V_2^\ast=(1+r)+h(1+gr)$ | $1+gr+r^2+r^3$ |
| 11 | $(1-rg,\ -(1-r))$ | $r(1-r)+h(1-gr)$ | $1+r-r^2-gr$ |
| 1.0 | $(1-r^2g,\ 1-r^2)$ | $(1-r^2)+h(1-gr^2)$ | $1-r^2g+r^2-r^4$ |
| 1.1 | $(1+r^2g,\ -(1+r^2))$ | $r(1+r^2)+h(1+gr^2)$ | $1+r+r^3+gr^2$ |

In addition, $P_0=2+r$ and $P_1=1+2r$.

*Proof.*
- **States.** These are direct applications of the child map from $z_\mp=(1,\pm rg)$. The sign of $m$ at every node is fixed for $r\in(0,1)$.
- **$N_w$.** $c_e\cdot rg\,x=ux$ for $m=rgx>0$, and $c_o\cdot rg\,x=rux$ for $m=-rgx<0$.
- **$L_w$.** Take a query at gap 1 or 2, so $m'\in\{m,-rm\}$, with sign $s$. The leaf has $m_\ell=-r\mu$ with $\mu=m'+gsD$, and $F_0=(u/g)(\mu^-+r\mu^+)$ because $c_o=rc_e$.
  - If $m>0$: the largest of the four options is $m'=-rm$, $s=-1$, giving $L=D+rm/g$. It beats $r(m+gD)$, which in turn beats the other two options.
  - If $m<0$: the largest is $m'=m$, $s=-1$, giving $L=D+|m|/g$.
- **Both leaves of a node.** Promoting on both children of one query is dominated by promoting at the node: by Lemma 2(a) there, $\tfrac12\sum_sF_0(w_s)\le F_0(w)+v_1D$. So a node offers only the options "nothing", "best leaf" (risk ⅛) and "promote" (risk ¼). ∎

**[N]** These formulas agree with direct evaluation on the state space to $4\times10^{-16}$ at four cells, and through the frontier match below everywhere on the grid.

**Lagrangian in closed form [P].** At the root $m=0$, so waiting does nothing. Also $3v_1/u=\tfrac12(P_0+P_1)$, so promoting at the root is the same as querying and promoting on both branches. In units of $u$ (with $\lambda$ also measured in units of $u$),
$$\hat\Lambda_3(z_\varnothing)/u=\Lambda_0(\lambda)+\Lambda_1(\lambda),$$
$$\Lambda_s=\max\Big\{0,\ \tfrac{P_s-\lambda}2,\ n_{s0}+n_{s1},\ n_{s.0}+n_{s.1}\Big\},\qquad n_w=\max\Big\{0,\ \tfrac{L_w-\lambda}8,\ \tfrac{N_w-\lambda}4\Big\}.$$

## 4. Orderings that hold for every $(r,g)\in(0,1)^2$ [P]

Each item below is a one-line difference with all terms nonnegative.

**(a) Every leaf satisfies $L_w\le Z$.**
- $Z-L_{00}=r+2gr+r^3$
- $Z-L_{0.0}=r(1-r^3)+gr(1-r)$
- $Z-L_{0.1}=r^2+r^3+gr+gr^2$
- $Z-L_{10}=r-r^3$
- $Z-L_{11}=2r^2+2gr$
- $Z-L_{1.0}=r+gr+gr^2+r^4$
- $Z-L_{1.1}=(1-r)(r^2+gr)$

**(b) Every node other than 10 satisfies $N_w\le W$, and $W<V$.**
- $W-N_{00}=(r+r^2)(1+hg)$
- $W-N_{01}=(1-r)(1-hgr)$
- $W-N_{0.1}=1-r+r^2+r^3+2hgr^2$
- $W-N_{11}=1-r+2r^2+hg(r+r^2)$
- $W-N_{1.0}=2r^2(1+hg)$
- $W-N_{1.1}=(1-r)(1+r^2)$
- $V-W=r(1-r)(1+hg)$

**(c) Comparisons with $V$.** $P_1<P_0$, and $V-Z=\tfrac12(1-r)(1+2r-gr)>0$. Also $V\ge P_0\iff r\ge r^\ast$.

**(d) The "small" items.** Let $\mu:=2W-Z$.
- For $r\ge1/3$, each of $L_{00},N_{00},L_{0.1},N_{0.1},L_{11},N_{11},L_{1.0},N_{1.0},P_1$ is at most $\max\{P_1,L_{1.1}\}$. The bounds used are $N_{00}\le(3-r)/2$, $N_{0.1},N_{11}\le(1+3r)/2$ and $N_{1.0}\le(3+r)/2$; the other five are at most $1+2r$ at sight. The region has $r>r^\ast(g)\ge\sqrt2-1>1/3$.
- $L_{1.1}-N_{1.1}=(1-h)(1+gr^2)>0$.
- $\mu-L_{1.1}=(1-r)\,[1+r^2-gr(1+r)]>0$.
- If $Z>P_0$ (equivalently $r^2+gr>1$), then $L_{1.1}-P_1=r(r^2+gr-1)>0$.

Hence, when $Z>P_0$, every small item and $N_{1.1}$ lie strictly below $\mu$.

**[N]** All of (a)–(d) were also checked on a $500\times300$ grid of $(0,1)^2$ with no violation.

## 5. Theorem

Let $\beta=\alpha-\tfrac14\in(0,\tfrac14]$. Let $H(\beta)$ be the least concave majorant, on $[0,\tfrac14]$, of the four points
$$(0,0),\quad(\tfrac18,\tfrac Z8),\quad(\tfrac14,\tfrac W4),\quad(\tfrac12,\tfrac{P_0}2).$$
Explicitly, with the four regimes as below (they are exhaustive and give a continuous result):

| regime | condition | $H(\beta)$ |
|---|---|---|
| R1 | $Z\le P_0$ and $W\le P_0$ | $(2+r)\beta$ |
| R2 | $Z>P_0$ and $3W\le Z+2P_0$ | $Z\beta$ for $\beta\le\frac18$; $\ \frac Z8+(\beta-\frac18)\frac{4P_0-Z}3$ for $\beta\ge\frac18$ |
| R3 | $Z>P_0$, $3W>Z+2P_0$ and $Z>W$ | $Z\beta$ for $\beta\le\frac18$; $\ \frac Z8+(\beta-\frac18)(2W-Z)$ for $\beta\ge\frac18$ |
| R4 | $W>P_0$ and $W\ge Z$ (the remaining cases) | $W\beta$ |

**Theorem [P].** Let $B=3$, $d=1$, $c=k=0$, $q=1/2$, symmetric chain, $e<1/2$. Suppose $r^\ast(g)<r\le r_A(g)$ and $\tfrac14<\alpha\le\tfrac12$. Then
$$\lim_T\frac{\mathrm{VOI}_I(T)}{u}=\frac V4+H(\alpha-\tfrac14),\qquad \lim_T\rho_\Gamma(T)=1-\frac{12(1+r)\alpha}{(1+r)(3+gr)+8H(\alpha-\frac14)} .$$
Here $V=(1+r)(3+gr)/2$, $Z=1+r+r^2+gr$, $W=1+r^2+\tfrac{1+r}2(1+gr^2)$ and $P_0=2+r$. At $\alpha=1/4$ the formula gives $gr/(3+gr)$, matching Theorem part 3 of `B3_PROOF_ATTEMPT.md`.

R1 written out:
$$\lim\rho=1-\frac{12(1+r)\alpha}{(1+r)(3+gr)+2(2+r)(4\alpha-1)} .$$

R4 written out: the same formula with $W$ in place of $2+r$.

### Upper bound (dual certificate)

By Lemmas 1L and 2L, $\mathrm{VOI}_I(T)/u\le\lambda\alpha+\Lambda_0(\lambda)+\Lambda_1(\lambda)$ for every $T$. Choose $\lambda$ to be the slope of $H$ at $\beta$; at $\beta=1/8$ in R2 or R3 either adjacent slope works. It then suffices to show two things:
- **(i)** $\Lambda_1(\lambda)=(V-\lambda)/4$;
- **(ii)** $\Lambda_0(\lambda)=H^\ast(\lambda):=\max\{0,\frac{Z-\lambda}8,\frac{W-\lambda}4,\frac{P_0-\lambda}2\}$, i.e. $H(\beta)-\lambda\beta$.

Together they give the bound $\lambda\alpha+H(\beta)-\lambda\beta+(V-\lambda)/4=V/4+H(\beta)$.

In every case $\lambda\le V$: the multipliers used are $P_0$, $Z$, $W$, $(4P_0-Z)/3<P_0$ and $\mu\le W$, all at most $V$ by §4(b),(c) and $r>r^\ast$. Also $L_{10}\le Z\le V$, so $n_{10}=(V-\lambda)/4$. Thus (i) reduces to:
- $n_{11}=n_{1.0}=n_{1.1}=0$;
- $P_1\le\lambda$.

**R1, $\lambda=P_0$.** By §4(a),(b), every leaf is at most $Z\le P_0$ and every node other than 10 is at most $W\le P_0$. Also $P_1<P_0$. So every $n_w$ with $w\ne10$ vanishes and $(P_0-\lambda)/2=0$. This gives $\Lambda_0=0=H^\ast(P_0)$ and $\Lambda_1=(V-P_0)/4$.

**R4, $\lambda=W$.** Here $W\ge Z$ and $W>P_0$. By the same orderings every $n_w$ vanishes except $n_{10}$ and $n_{0.0}=0$, and $P_0,P_1<W$. So $\Lambda_0=0=H^\ast(W)$ and $\Lambda_1=(V-W)/4$.

**R2 and R3, first piece, $\lambda=Z$.** In R2, $3W\le Z+2P_0<3Z$; in R3, $Z>W$ by definition. So every node other than 10 is at most $W<Z$, every leaf is at most $Z$, and $P_1<P_0<Z$. Hence $\Lambda_0=0=H^\ast(Z)$ and $\Lambda_1=(V-Z)/4$.

**R2, second piece, $\lambda_b=(4P_0-Z)/3$.**
- $H^\ast(\lambda_b)=\frac{Z-\lambda_b}8=\frac{P_0-\lambda_b}2$, since this is the slope of the chord from $A$ to $C$.
- The R2 condition $3W\le Z+2P_0$ is equivalent to $\lambda_b\ge\mu$. So by §4(d) all small items, $L_{1.1}$, $N_{1.1}$ and $P_1$ lie below $\lambda_b$. Therefore $n_{00}=n_{0.1}=n_{11}=n_{1.0}=n_{1.1}=0$, which gives (i).
- $n_{01}\le\frac{Z-\lambda_b}8$. This needs $2N_{01}-Z\le\lambda_b$, i.e. $3N_{01}\le Z+2P_0$, which follows from $N_{01}<W$ and the R2 condition.
- $n_{0.0}\le\frac{Z-\lambda_b}8$. This needs $L_{0.0}\le Z$ (§4(a)) and $3W\le Z+2P_0$.

Therefore $\Lambda_0(\lambda_b)=H^\ast(\lambda_b)$.

**R3, second piece, $\lambda=\mu=2W-Z$.**
- $H^\ast(\mu)=\frac{Z-\mu}8=\frac{W-\mu}4$, since this is the slope of the chord from $A$ to $B$.
- $\frac{P_0-\mu}2\le H^\ast$ is equivalent to $2P_0\le3W-Z$, which is the R3 condition.
- $n_{01}\le\frac{Z-\mu}8$ is equivalent to $N_{01}\le W$.
- $n_{0.0}=\max\{\frac{L_{0.0}-\mu}8,\frac{W-\mu}4\}=H^\ast$.
- By §4(d), $n_{00}=n_{0.1}=0$ and (i) holds.

∎ (upper bound)

### Lower bound (explicit plans) [P]

All plans query at time 1. On $Y_1=1$ they query at 2 and promote at 3 iff $Y_2=0$, then spend the last label far ahead. This is ray (c): risk ¼, gain $\to uV/4$. On $Y_1=0$ (state $z_-$ at time 2) they spend the remaining budget $\beta$:
- **R1.** Promote at 2 with probability $2\beta$; the two free labels are far apart.
- **R4.** Stay idle at 2 and query at 3; if $Y_3=0$, promote with probability $4\beta$, keeping one free label.
- **R2 and R3, $\beta\le1/8$.** Query at 2; if $Y_2=1$ query at 3; if $Y_3=0$ promote with probability $8\beta$. This is the cylinder $\{0,1,0\}$ with no free label.
- **R2, $\beta>1/8$.** Draw a private coin at the $Y_1=0$ node:
  - with probability $\theta=(8\beta-1)/3$, promote at once;
  - otherwise run the $\{0,1,0\}$ plan at full weight.
- **R3, $\beta>1/8$.** Draw a private coin at the $Y_1=0$ node:
  - with probability $\theta=8\beta-1$, run the R4 branch plan at full weight;
  - otherwise run the $\{0,1,0\}$ plan.

Each risk equals $\alpha$ exactly. Each gain tends to $u[V/4+H(\beta)]$ by Lemma 2(b) and Lemma 5 of `B3_PROOF_ATTEMPT.md`, with spacing $L\to\infty$ and $T-3L\to\infty$. In every plan the promoted node has $m>0$, so using $m^+$ in the promotion round loses nothing. Combined with $\lim\mathrm{VOI}_A=3v_1\alpha$, this proves the theorem. ∎

## 6. Regime boundaries

The boundary formulas and the triple point are **[P]**, by direct algebra. The regime sequence by $e$ and the threshold table are **[N]**: they come from bisection on a grid of $e$. The theorem does not depend on that ordering.

For fixed $r$, every item is affine in $g$, so each boundary is explicit:

| boundary | condition | closed form |
|---|---|---|
| $Z=P_0$ | $r^2+gr=1$ | $g=(1-r^2)/r$ |
| $W=P_0$ | $gr^3+(2+g)r^2-r-1=0$ | $g=\frac{(1-r)(1+2r)}{r^2(1+r)}$ |
| $3W=Z+2P_0$ | $3gr^3+(4+3g)r^2-(3+2g)r-1=0$ | |
| $Z=W$ | $gr(2+r)=1$ | |
| region | $r^\ast$: $g=\frac{1-r}{r(1+r)}$ | $r_A$: $g=\frac{(1-r)(3+2r)}{r(1+r)}$ |

The three curves $Z=P_0$, $W=P_0$ and $3W=Z+2P_0$ meet at a single point, where $r^3+2r^2-r-1=0$:
$$r_0=0.80194,\qquad g_0=(1-r_0^2)/r_0=0.4450\quad(e_0=0.1665) .$$

The regime sequence depends on $e$:
- **$e<e_0$:** $r$ increasing through $(r^\ast,r_A]$ gives R1 → R2 → R3, switching at $r_Z$ and $r_{23}$.
- **$e>e_0$:** R1 → R4, switching at $r_W$.

| $e$ | $r^\ast$ | R1→R2 ($r_Z$) | R1→R4 ($r_W$) | R2→R3 ($r_{23}$) | $r_A$ |
|---|---|---|---|---|---|
| 0.01 | 0.42261 | 0.62912 | – | 0.70932 | 0.72862 |
| 0.05 | 0.45844 | 0.67390 | – | 0.73009 | 0.76022 |
| 0.10 | 0.50875 | 0.72995 | – | 0.75883 | 0.79973 |
| 0.15 | 0.56585 | 0.78458 | – | 0.79076 | 0.83849 |
| 0.20 | 0.63017 | – | 0.82955 | – | 0.87557 |
| 0.25 | 0.70156 | – | 0.87067 | – | 0.90986 |
| 0.30 | 0.77848 | – | 0.91022 | – | 0.94020 |
| 0.40 | 0.92839 | – | 0.97456 | – | 0.98428 |

At $e=0.1$, for example, the plan "(c) plus (b)" is exact for $r\le0.72995$ and too small above that. The paper's cell $\eta=3/4$ ($r=1/2<r^\ast$) lies in the old branch. Its cell $\eta=9/10$ ($r=0.8>r_A$) is still outside every proved range.

## 7. Numerical checks [N]

**Closed form against exact enumeration.** `alpha_gap.py check` covers 3,920 cells: 98 values of $e\in[0.005,0.49]$, times 40 values of $r$ in $(r^\ast,r_A]$. It does two things:
- Checks the certificate inequalities (i) and (ii) at the regime multipliers. There were no failures.
- Compares the closed form with the upper concave hull of every pure plan on the state space (gaps {1,2}, with $\Phi$ as promoted value), at $\alpha\in\{.26,.3,.35,.375,.4,.45,.5\}$. The largest difference is $6.6\times10^{-14}$.

**Against the dense RB-DP solver.** These runs use `solver_policy`, lattice mode, causal and iid modes, and $\rho=(U_A-U_I)/(C_0-U_I)$. The last column is the "(c) plus (b)" value, shown for contrast.

| $r$ | $e$ | regime | $\alpha$ | limit (Theorem) | solver $T=200$ | solver $T=300$ | error at $T=300$ | "(c)+(b)" |
|---|---|---|---|---|---|---|---|---|
| 0.550 | 0.10 | R1 | 0.3 | 0.102259 | 0.102259 | 0.102259 | +2.2e-08 | 0.102259 |
| 0.550 | 0.10 | R1 | 0.4 | 0.098794 | 0.098794 | 0.098794 | -7.3e-11 | 0.098794 |
| 0.550 | 0.10 | R1 | 0.5 | 0.096702 | 0.096702 | 0.096702 | +3.3e-08 | 0.096702 |
| 0.700 | 0.10 | R1 | 0.3 | 0.118359 | 0.118360 | 0.118360 | +9.5e-07 | 0.118359 |
| 0.700 | 0.10 | R1 | 0.4 | 0.103454 | 0.103455 | 0.103454 | +6.7e-08 | 0.103454 |
| 0.700 | 0.10 | R1 | 0.5 | 0.094267 | 0.094267 | 0.094267 | -1.3e-08 | 0.094267 |
| 0.700 | 0.20 | R1 | 0.3 | 0.073906 | 0.073907 | 0.073906 | +3.0e-07 | 0.073906 |
| 0.700 | 0.20 | R1 | 0.4 | 0.069386 | 0.069387 | 0.069386 | +3.0e-07 | 0.069386 |
| 0.700 | 0.20 | R1 | 0.5 | 0.066652 | 0.066652 | 0.066652 | +4.3e-08 | 0.066652 |
| 0.800 | 0.20 | R1 | 0.3 | 0.079336 | 0.079339 | 0.079338 | +1.7e-06 | 0.079336 |
| 0.800 | 0.20 | R1 | 0.4 | 0.068805 | 0.068807 | 0.068805 | +4.6e-07 | 0.068805 |
| 0.800 | 0.20 | R1 | 0.5 | 0.062370 | 0.062371 | 0.062370 | +2.1e-07 | 0.062370 |
| 0.700 | 0.05 | R2 | 0.3 | 0.146050 | 0.146051 | 0.146051 | +2.3e-07 | 0.143325 |
| 0.700 | 0.05 | R2 | 0.4 | 0.127935 | 0.127936 | 0.127935 | +2.2e-07 | 0.122948 |
| 0.700 | 0.05 | R2 | 0.5 | 0.113190 | 0.113191 | 0.113190 | +1.2e-07 | 0.110250 |
| 0.750 | 0.10 | R2 | 0.3 | 0.125850 | 0.125851 | 0.125850 | +3.9e-07 | 0.123783 |
| 0.750 | 0.10 | R2 | 0.4 | 0.109194 | 0.109195 | 0.109195 | +2.9e-07 | 0.105431 |
| 0.750 | 0.10 | R2 | 0.5 | 0.096256 | 0.096257 | 0.096256 | +1.1e-07 | 0.094047 |
| 0.788 | 0.15 | R2 | 0.3 | 0.102561 | 0.102563 | 0.102562 | +9.0e-07 | 0.102207 |
| 0.788 | 0.15 | R2 | 0.4 | 0.087617 | 0.087619 | 0.087618 | +1.0e-06 | 0.086977 |
| 0.788 | 0.15 | R2 | 0.5 | 0.077962 | 0.077963 | 0.077962 | +1.9e-07 | 0.077588 |
| 0.745 | 0.05 | R3 | 0.3 | 0.156712 | 0.156713 | 0.156712 | +3.9e-07 | 0.149474 |
| 0.745 | 0.05 | R3 | 0.4 | 0.139927 | 0.139928 | 0.139928 | +3.7e-07 | 0.125863 |
| 0.745 | 0.05 | R3 | 0.5 | 0.122202 | 0.122202 | 0.122202 | +7.4e-08 | 0.111056 |
| 0.790 | 0.10 | R3 | 0.3 | 0.134209 | 0.134211 | 0.134210 | +1.3e-06 | 0.128132 |
| 0.790 | 0.10 | R3 | 0.4 | 0.119800 | 0.119802 | 0.119800 | +4.0e-07 | 0.107141 |
| 0.790 | 0.10 | R3 | 0.5 | 0.107098 | 0.107100 | 0.107098 | +4.4e-07 | 0.094055 |
| 0.810 | 0.15 | R3 | 0.3 | 0.106613 | 0.106619 | 0.106613 | +7.6e-07 | 0.104008 |
| 0.810 | 0.15 | R3 | 0.4 | 0.093074 | 0.093080 | 0.093074 | +9.0e-07 | 0.087432 |
| 0.810 | 0.15 | R3 | 0.5 | 0.083736 | 0.083743 | 0.083737 | +2.9e-07 | 0.077189 |
| 0.850 | 0.20 | R4 | 0.3 | 0.084075 | 0.084163 | 0.084079 | +3.9e-06 | 0.082152 |
| 0.850 | 0.20 | R4 | 0.4 | 0.073244 | 0.073333 | 0.073248 | +4.0e-06 | 0.068802 |
| 0.850 | 0.20 | R4 | 0.5 | 0.066622 | 0.066711 | 0.066625 | +3.7e-06 | 0.060604 |
| 0.870 | 0.20 | R4 | 0.3 | 0.087106 | 0.087399 | 0.087115 | +8.7e-06 | 0.083294 |
| 0.870 | 0.20 | R4 | 0.4 | 0.077653 | 0.077948 | 0.077661 | +8.7e-06 | 0.068849 |
| 0.870 | 0.20 | R4 | 0.5 | 0.071886 | 0.072183 | 0.071895 | +8.8e-06 | 0.059962 |
| 0.900 | 0.25 | R4 | 0.3 | 0.064097 | 0.065879 | 0.064239 | +1.4e-04 | 0.061407 |
| 0.900 | 0.25 | R4 | 0.4 | 0.056911 | 0.058707 | 0.057055 | +1.4e-04 | 0.050742 |
| 0.900 | 0.25 | R4 | 0.5 | 0.052546 | 0.054350 | 0.052690 | +1.4e-04 | 0.044226 |

How to read the table:
- **R1–R3.** At $T=200$ the largest error is $6.3\times10^{-6}$. At $T=300$ it falls to $1.7\times10^{-6}$. Every error above $10^{-7}$ shrinks from $T=200$ to $T=300$. The one exception is $(0.7,0.2,0.5)$, which goes from $-2.4\times10^{-8}$ to $+4.3\times10^{-8}$; errors that small are at the solver's numerical floor. In R2 and R3 the "(c)+(b)" value is off by $3.5\times10^{-4}$ to $1.4\times10^{-2}$. That is 390 to $1.5\times10^5$ times the $T=300$ solver error, so the solver clearly picks out the new plans.
- **R4, error source.** At $T=200$ the errors grow with $r$: $9\times10^{-5}$ at $r=.85$, $3\times10^{-4}$ at $.87$ and $1.8\times10^{-3}$ at $.9$. They barely depend on $\alpha$, and at $T=300$ they fall to $4\times10^{-6}$, $9\times10^{-6}$ and $1.4\times10^{-4}$. This is slow convergence in $T$, not a fault in the formula. The proved $\alpha=0.1$ value $gr/(3+gr)$ at $(r,e)=(.9,.25)$ shows the same error (`alpha_gap_solver.py T control`): $+1.8\times10^{-3}$ at $T=200$ and $+1.4\times10^{-4}$ at $T=300$. The error sits mainly on the adaptive side: $\mathrm{VOI}_A$ rises from 0.33684 to 0.33745 between $T=200$ and $T=300$, while $\mathrm{VOI}_I$ moves by $2\times10^{-5}$.
- **R4, conclusion.** At $T=300$ the "(c)+(b)" value is off by 19 to 1,600 times the remaining solver error. The weakest case is $(.9,.25,\alpha=.3)$.

## 8. What is not proved

- **$r>r_A(g)$** for any $\alpha$, including the paper's $\eta=9/10$, $e=1/10$ cell. The i.i.d. frontier of §3–§5 holds for every $r>r^\ast(g)$, because Lemmas 1L and 2L, the item list and the certificate do not use $r\le r_A$. (Below $r^\ast$ it fails, because the certificate needs $V\ge P_0$.) The numerical checks cover only $r\le r_A$. The obstacle is the adaptive side: $\Phi_k=F_0+kv_1D$ is no longer an adaptive supersolution at $k=2$ (Lemma 3 there).
- **$\alpha>1/2$.** The same item list gives the whole frontier, because $\mathrm{VOI}_A=3v_1\alpha$ holds up to $\alpha=1$ for $r\le r_A$. But the hull then involves branch-1 items and further breakpoints. It is not worked out here.
- **Dependencies.** The proof relies on the risk recursion of Lemma 1 in `B3_PROOF_ATTEMPT.md` (the paper's Lemma `lem:risk` at $d=1$, under which the i.i.d. risk is the fair-coin probability of promotion) and on Lemma 2 there. Both are proved in that note and are not re-derived here.
- **Finite $T$.** Only limits are covered. The upper bound holds for every $T$; the lower bound holds only as $T\to\infty$.

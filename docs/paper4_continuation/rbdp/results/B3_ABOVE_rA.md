# B = 3 premium limit above $r_A$: closed form and proof

Status: **PROVED** for every $r\in(r_A(g),1)$ and $\alpha\le1/4$. The limit is piecewise, with one further threshold $r_B(g)$. For $\alpha\in(1/4,1/2]$ only the adaptive side is proved; the i.i.d. side there is characterised numerically at one cell.

This note continues `B3_PROOF_ATTEMPT.md`, and its notation, lemma numbers and labels are used throughout:
- **[P]** = PROVED;
- **[N]** = CHECKED NUMERICALLY;
- **[C]** = CONJECTURED.

The setting is $B=3$, $d=1$, $c=k=0$, $q=1/2$, with the symmetric anti-persistent chain. Write $r=2\eta-1$, $g=(1-2e)^2$, $u=gr/(1-r^2)$ and $v_1=gr/(2(1-r))=\tfrac{1+r}2u$.

## 0. Result

Define two polynomials:

$$q_A(r)=(2+g)r^2+(1+g)r-3,\qquad f_B(r)=(2+g)r^3+gr^2-r-1 .$$

$r_A$ is the root of $q_A$ in $(0,1)$, as before. $r_B$ is the unique root of $f_B$ in $(0,1)$; uniqueness holds because $f_B(0)=-1$, $f_B(1)=2g>0$ and $f_B$ is a cubic with $f_B''>0$ on $(0,1)$.

**Theorem (extends Theorem 3(5)) [P].** For every $r\in(0,1)$ and every $T$,

$$\frac{\mathrm{VOI}_A(T)}{\alpha}\ \le\ \Sigma^A:=3v_1+\frac u4\big(q_A(r)^+ + f_B(r)^+\big).$$

For $\alpha\le1/2$ we have $\lim_T\mathrm{VOI}_A(T)/\alpha=\Sigma^A$. Combined with Lemma 4 and Lemma 5(c) (i.i.d. side, $\alpha\le1/4$), this gives the following for $r^\ast\le r<1$ and $\alpha\le1/4$:

$$\lim_T\rho_\Gamma(T)=1-\frac{\Sigma^A}{V_2^\ast}=\frac{gr}{3+gr}-\frac{q_A(r)^+ + f_B(r)^+}{2(1+r)(3+gr)} .$$

The same formula written piecewise:

| range | $\lim\rho_\Gamma$ |
|---|---|
| $r^\ast\le r\le r_A$ | $\dfrac{gr}{3+gr}$ (Theorem 3(5), unchanged) |
| $r_A\le r\le r_B$ | $\dfrac{3-(1-g)r-(2-g)r^2}{2(1+r)(3+gr)}$ |
| $r_B\le r<1$ | $\dfrac{4+gr-2r^2-(2+g)r^3}{2(1+r)(3+gr)}$ |

Properties:
- The limit is continuous in $r$.
- For $r>r_A$ it lies strictly below $gr/(3+gr)$.
- $r^\ast<r_A<r_B$ always holds (§3).

Thresholds:

| $e$ | 0.05 | 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.40 |
|---|---|---|---|---|---|---|---|
| $r^\ast$ | 0.45844 | 0.50875 | 0.56585 | 0.63017 | 0.70156 | 0.77848 | 0.92839 |
| $r_A$ | 0.76022 | 0.79973 | 0.83849 | 0.87557 | 0.90986 | 0.94020 | 0.98428 |
| $r_B$ | 0.77131 | 0.80753 | 0.84360 | 0.87862 | 0.91147 | 0.94091 | 0.98433 |

**The paper's cell $\eta=9/10$, $e=1/10$.** Here $r=0.8\in(r_A,r_B)=(0.79973,0.80753)$, so the middle row applies:

$$\lim\rho_\Gamma=\frac{3-0.36\cdot0.8-1.36\cdot0.64}{2\cdot1.8\cdot3.512}=\frac{1.8416}{12.6432}=0.145659\ldots,$$

compared with $gr/(3+gr)=0.145786$. The dense solver at $T=150$ gives 0.14568 (`b3_limit_scan_v1.txt`), and the exact recursion gives 0.145666 at $T=150$ and 0.145659 at $T=300$.

Also $\lim\mathrm{VOI}_A/(3v_1\alpha)=1+\dfrac{q_A^++f_B^+}{6(1+r)}$. At $e=0.05$, $r=0.9$ this is $1.14997$, i.e. $\mathrm{VOI}_A/\alpha\to12.575$ against $3v_1=10.935$, which reproduces the solver's 12.57 against 10.94 (those figures were at $e=0.05$, not $e=0.1$). At $e=0.1$, $r=0.9$ the limit is $9.5172$ against $3v_1=8.64$.

## 1. Adaptive upper bound [P]

Lemma 1 (supersolution principle) is used with a new $\Phi$ at depth $k=2$ and $k=3$; $\Phi_0$ and $\Phi_1$ are unchanged. Throughout:
- $\Phi_0=F_0$;
- $\Phi_1(z)=F_0(z)+v_1D$;
- $\Phi_2^{\rm old}(z)=F_0(z)+2v_1D$.

Lemma 3 already gives conditions (1)–(3) for $\Phi_1$ at every state.

**Definition.** At every state $z$ with two labels left,

$$\Phi_2(z):=\max\Big\{\Phi_2^{\rm old}(z),\ \sup_{j\ge0}\Phi_1\big((\rho^jz)_+\big)\Big\}.$$

The second term is the best "wait $j$ rounds, query, promote only on the unforced label" ray.

**Lemma 6 [P].** $\Phi_2$ satisfies conditions (1)–(3) of Lemma 1 at every state.

*Proof.*
1. $\Phi_2\ge\Phi_2^{\rm old}\ge F_2$ by Lemma 2(b).
2. For waiting, $\Phi_2^{\rm old}(\rho z)\le\Phi_2^{\rm old}(z)$, since $F_0(\rho z)\le F_0(z)$ and $D$ is unchanged. The supremum over $j\ge0$ at $\rho z$ is a sub-supremum of the one at $z$.
3. For a query, $Q^{\rm A}(\Phi_1(z_-),\Phi_1(z_+))=\max\{\Phi_1(z_+),\tfrac12(\Phi_1(z_-)+\Phi_1(z_+))\}$:
   - the first entry is the $j=0$ term of the supremum;
   - the second is at most $\Phi_2^{\rm old}(z)$ by Lemma 2(a), which is the "average term" of Lemma 3. ∎

**Lemma 7 (values at the two root children) [P].** Write $z=(D,xD)$. For $x\ge0$,

$$\Phi_1(z_+)=D\big[ru(1+x/g)+v_1(1+x)\big],$$

which is strictly increasing in $x$. For $x<0$, $\Phi_1(z_+)\le\Phi_2^{\rm old}(z)$.

*Proof.* For $x\ge0$, $z_+=(D(1+x),-rD(x+g))$ has $m<0$. Then $F_0(z_+)=c_o\,rD(x+g)=(ru/g)D(x+g)$, using $c_o r=r^2/(1-r^2)=ru/g$. The $x<0$ statement is the unforced case $-g<x<0$ or $x\le-g$ of Lemma 3. Those cases hold for $k=2$ with no condition on $r$: they use only $ru\le v_1$. I re-derived both. ∎

The children of the root query are $z_-=(1,gr)$ and $z_+=(1,-gr)$, and waiting maps $x\mapsto -rx$. Only the following waits give $x>0$:
- **From $z_-$:** even $j$, with $x=gr\cdot r^{j}$, maximised at $j=0$, $x=gr$.
- **From $z_+$:** odd $j$, with $x=gr^{j+1}$, maximised at $j=1$, $x=gr^2$.

By Lemma 7 and $\Phi_2^{\rm old}(\rho^jz)\le\Phi_2^{\rm old}(z)$:

$$\sigma_-:=\Phi_2(z_-)=\max\{u+2v_1,\ ru(1+r)+v_1(1+gr)\}=u+2v_1+\tfrac u2\,q_A^+,$$
$$\sigma_+:=\Phi_2(z_+)=\max\{ru+2v_1,\ ru(1+r^2)+v_1(1+gr^2)\}=ru+2v_1+\tfrac u2\,f_B^+ .$$

The two differences are exact identities:
- $ru(1+r)+v_1(1+gr)-(u+2v_1)=\tfrac u2q_A(r)$;
- $ru(1+r^2)+v_1(1+gr^2)-(ru+2v_1)=\tfrac u2f_B(r)$.

To derive them, substitute $v_1=\tfrac{1+r}2u$ and expand. They are also checked in exact rational arithmetic at 400 random points (`rA_exact.py`).

**Root.** Only the root, which is invariant under waiting, is reachable with three labels left. Put

$$\Phi_3(z_\varnothing):=\max\{3v_1,\ \sigma_+,\ \tfrac12(\sigma_-+\sigma_+)\}.$$

The conditions of Lemma 1 at the root follow:
- (1) holds because $F_3\le3v_1$ by Lemma 2(b).
- (2) is trivial, since the root is invariant under waiting.
- (3) holds by definition.

Each candidate in $\sigma_-$ dominates the corresponding one in $\sigma_+$: $u\ge ru$ and $r\ge r^2$. So $\sigma_-\ge\sigma_+$, and

$$\tfrac12(\sigma_-+\sigma_+)=\tfrac12\big((1+r)u+4v_1\big)+\tfrac u4(q_A^++f_B^+)=3v_1+\tfrac u4(q_A^++f_B^+)\ \ge 3v_1 .$$

So $\Phi_3(z_\varnothing)=\Sigma^A$, and Lemma 1 gives $\mathrm{VOI}_A(T)\le\alpha\Sigma^A$ for every $T$ and every $\alpha$. ∎

For $r\le r_A$ both positive parts vanish, which recovers Lemma 3. The bound is attained at the root, by the plans of §2.

## 2. Adaptive lower bound [P]

For a plan, write $R$ for its adaptive risk, computed with the recursion of Lemma 1:

$$R=\pi+(1-\pi)\big[(1-\kappa)R_\varnothing+\kappa\max\{R_-,\tfrac12(R_-+R_+)\}\big].$$

Below, "free labels" means that after promotion the learner plays $\mathbf 1\{w>0\}$ and spends its remaining labels $L$ rounds apart (Lemma 2(b)). Promotion is always placed at a round with $m\ge0$, so the bound $m_t^+$ used inside $F$ is attained. Waiting one round from a state with $m<0$ leaves $F_0$ unchanged, since its $m^+$ is 0, and leaves $D$ unchanged.

**Plan I (for $r_A<r\le r_B$).**
- Query at 1.
- Branch $Y_1=0$ ($z_-$): query at 2. On $Y_2=1$, wait one round and promote at 4 with one free label. On $Y_2=0$, never promote. This gives $R_-=\max\{0,\tfrac12\}=\tfrac12$.
- Branch $Y_1=1$ ($z_+$, $m<0$): wait one round. At 3, promote with probability ½ with two free labels; otherwise never promote. This gives $R_+=\tfrac12$.
- Root: $R=\max\{\tfrac12,\tfrac12\}=\tfrac12$.

The unnormalised gain is $\tfrac12\big[\tfrac12G_{-+}+\tfrac12G_+^{\rm prom}\big]$, with $G_{-+}\to\Phi_1(z_{-+})$ and $G_+^{\rm prom}\to\Phi_2^{\rm old}(z_+)$. So the ratio tends to $\tfrac12(\sigma_-+\sigma_+)$, using $\sigma_+=ru+2v_1$ here.

**Plan II (for $r>r_B$).** Same as Plan I, except in branch $Y_1=1$:
- wait one round (now $x=gr^2>0$);
- query at 3;
- on $Y_3=1$, wait one round and promote at 5 with one free label;
- on $Y_3=0$, never promote.

This gives $R_+=\tfrac12$ and $R=\tfrac12$, and the ratio tends to $\tfrac12(\sigma_-+ru(1+r^2)+v_1(1+gr^2))$.

The truncation error is $O(r^L+r^{T-3L})$, as in Lemma 5. Mixing either plan with never-promote at probability $2\alpha$ gives a feasible plan for $\alpha\le1/2$, with $\mathrm{VOI}_A(T)\ge\alpha\cdot\text{ratio}(T)$. Together with §1, $\lim_T\mathrm{VOI}_A/\alpha=\Sigma^A$ for $\alpha\le1/2$. ∎

The two branch risks must be equal, which is why branch $+$ in Plan I is randomised. With $R_+=1$ the ratio would only be $(\sigma_-+2\sigma_+)/3$.

## 3. Ordering of thresholds and the i.i.d. side [P]

- **$r_A<r_B$.** $f_B(r)=r\,q_A(r)-(1-r)^2$ holds identically. So $f_B<0$ wherever $q_A\le0$, i.e. on $(0,r_A]$, and in particular $f_B(r_A)=-(1-r_A)^2<0$. Hence $r_B>r_A$, and the switch in $\sigma_+$ never occurs before the switch in $\sigma_-$.
- **$r^\ast<r_A$.** At $r_A$, $gr_A^2+(1+g)r_A=3-2r_A^2>1$, so $r_A>r^\ast$.
- **i.i.d. side.** Lemma 4 holds for all $r\in(0,1)$, and gives $\Psi_3(z_\varnothing)=V_2^\ast$ for $r\ge r^\ast$. Lemma 5(c) (the cylinder $\{Y_1=1,Y_2=0\}$, risk ¼) attains it. So $\lim\mathrm{VOI}_I/\alpha=V_2^\ast=\tfrac{(1+r)(3+gr)}2u$ for $\alpha\le1/4$.
- **Limit formula.** $1-\Sigma^A/V_2^\ast$ simplifies to the formula of §0, using $3v_1/V_2^\ast=3/(3+gr)$. The piecewise forms and the identities below are exact by the `rA_exact.py` check:
  - $\rho_{\rm mid}-\tfrac{gr}{3+gr}=-q_A/(2(1+r)(3+gr))$;
  - $\rho_{\rm high}-\rho_{\rm mid}=-f_B/(2(1+r)(3+gr))$.

## 4. Numerical checks [N]

All scripts are in `scripts/paper4_continuation/rbdp/review/b3_proof/` (copied from the scratchpad, not committed):
- `rA_fast.py`: the slope recursion of `slope.py`, with $F_0$ in closed form and an $O(T^3)$ loop. It agrees with `slope.py` to every printed digit at $T=30$.
- `rA_final.py`: compares the closed form, the finite-$T$ recursion and the explicit Plans I and II.
- `rA_solver.py`: the dense solver comparison.
- `rA_lag.py`: the i.i.d. Lagrangian.
- `rA_exact.py`: the identities.

**(a) Closed form vs exact recursion vs explicit plans** (`rA_final.py`). In every row, plan ≤ recursion ≤ limit holds at the stated $T$. The recursion value at finite $T$ **equals** $\max\{\text{Plan I},\text{Plan II}\}$ to all printed digits, so the two explicit plans are exactly optimal at finite $T$, not only in the limit. Below $r_A$ the Lemma 5(a) plan wins instead.

| $e$ | $r$ | $T$ | $\Sigma^A$ limit | recursion | Plan I / II | $\lim\rho$ (formula) | $\rho(T)$ |
|---|---|---|---|---|---|---|---|
| .10 | .79 ($<r_A$) | 300 | 3.6114286 | 3.6114286 | 3.5923 / 3.5624 | 0.144226 | 0.144226 |
| .10 | .80 | 300 | 3.8405689 | 3.8405689 | **3.8405689** / 3.8268 | 0.145659 | 0.145659 |
| .10 | .805 | 300 | 3.9744158 | 3.9744158 | **3.9744158** / 3.9696 | 0.144122 | 0.144122 |
| .10 | .81 ($>r_B$) | 300 | 4.1202973 | 4.1202973 | 4.1154 / **4.1202973** | 0.141576 | 0.141576 |
| .10 | .82 | 300 | 4.4477775 | 4.4477775 | 4.4214 / **4.4477775** | 0.134400 | 0.134400 |
| .10 | .85 | 300 | 5.7022423 | 5.7022423 | 5.5877 / **5.7022423** | 0.112692 | 0.112692 |
| .10 | .90 | 300 | 9.5171571 | 9.5171555 | 9.1055 / **9.5171555** | 0.075904 | 0.075904 |
| .10 | .95 | 600 | 21.0955266 | 21.0955219 | 19.706 / **21.0955219** | 0.038343 | 0.038343 |
| .05 | .80 | 300 | 5.0415840 | 5.0415840 | 4.9709 / **5.0415840** | 0.146905 | 0.146905 |
| .05 | .90 | 300 | 12.5749526 | 12.5749506 | 11.803 / **12.5749506** | 0.074841 | 0.074841 |
| .05 | .95 | 600 | 27.9106997 | 27.9106935 | 25.562 / **27.9106935** | 0.037771 | 0.037771 |
| .20 | .90 | 300 | 4.9655728 | 4.9655721 | 4.9177 / **4.9655721** | 0.077868 | 0.077868 |
| .20 | .95 | 600 | 10.9792567 | 10.9792543 | 10.630 / **10.9792543** | 0.039405 | 0.039405 |
| .30 | .95 | 600 | 4.5980896 | 4.5980886 | 4.5800 / **4.5980886** | 0.040273 | 0.040273 |

The i.i.d. recursion matches $V_2^\ast$ to $\le2\times10^{-6}$ in every row. Convergence in $T$ is slow for large $r$. At $(r,e)=(0.9,0.1)$:

| $T$ | $\rho(T)$ |
|---|---|
| 60 | 0.08999 |
| 120 | 0.07606 |
| 240 | 0.075904 |

**(b) Dense solver** (`solver_policy`, lattice mode; `rA_solver.py`). Cells: $(r,e)\in\{(.8,.1),(.82,.1),(.9,.1),(.95,.1),(.9,.05),(.9,.2)\}$, $\alpha\in\{.05,.1,.25,.3,.4,.5\}$, $T=60$; and $(.8,.1),(.9,.1)$ at $T=120$.
- **Exact agreement in some cells.** At $T\le40$ ($r=.8$) and at $T=60$ for $r\ge0.9$ with $\alpha\le0.1$, solver = recursion to all printed digits (e.g. $\rho=0.0899906$ at $r=.9$).
- **Small unexplained gap.** At larger $T$ the solver sits slightly *below* the recursion. The two sides are not always affected equally. Ratios solver/recursion, adaptive then i.i.d.:
  - $r=.8$, $T=50$: $0.999986$ and $0.999976$;
  - $r=.8$, $T=60$: $0.999844$ and $0.999911$;
  - $r=.8$, $T=120$: $0.999908$ and $0.999999$;
  - $r=.9$, $T=120$: $0.999582$ and $0.999585$.

  The effect on $\rho$ is at most $8\times10^{-5}$ (at $r=.8$, $T=120$: 0.145798 against 0.145720). It is **unexplained**, and is probably the solver's lattice or belief-key resolution (`_KEY_DIGITS=12`). It does not affect the theorem: the recursion is the proved upper bound, and the lower bound uses explicit plans whose finite-$T$ values equal the recursion.
- **$\alpha=0.25$ at $T=60$.** For $r\ge0.9$ the solver's i.i.d. ratio falls below the recursion ($vI/SI=0.994$ at $r=.9$). This is a finite-$T$ plan change, not a failure of the limit: at $T=120$, $\alpha=0.25$ gives the same ratio as $\alpha=0.05$ ($vI/SI=0.999585$).

**(c) $\alpha\in(1/4,1/2]$ [N, at $(r,e)=(0.8,0.1)$ only].** The adaptive side is still $\alpha\Sigma^A$ (§2 needs only $\alpha\le1/2$) **[P]**. The i.i.d. value $G_I(\alpha):=\lim\mathrm{VOI}_I$ is a concave envelope. I computed it with a Lagrangian DP, $\sup[\text{gain}-\lambda\,\text{risk}_{\rm iid}]$ (`rA_lag.py`, $T=120$, converged to about $10^{-5}$ at this $r$). On $[0,1]$ it is piecewise linear with these vertices:

| risk | gain | what is added | slope |
|---|---|---|---|
| ¼ | $\tfrac14V_2^\ast$ | cylinder $\{1,0\}$ | $V_2^\ast$ |
| ⅜ | $+\tfrac18u(1+r+r^2+gr)$ | adjacent cylinder $\{0,1,0\}$ | $u(1+r+r^2+gr)$ |
| ½ | $\tfrac14V_2^\ast+\tfrac14[u(1+r^2)+v_1(1+gr^2)]$ | cylinder $\{0,\cdot,0\}$, gap 2, replaces $\{0,1,0\}$ | |
| ¾, 1 | | | |

The ⅜ vertex adds to the ¼ one. At ½ the $\{0,1,0\}$ cylinder is dropped and replaced, so that row's gain is the full value.

The solver at $T=120$ reproduces this envelope to 5 digits at $\alpha=.3,.375,.5$. The resulting $\lim\rho_\Gamma(\alpha)=1-\alpha\Sigma^A/G_I(\alpha)$ at $(0.8,0.1)$:

| $\alpha$ | $\lim\rho_\Gamma$ (solver at $T=120$) |
|---|---|
| ≤ .25 | .14566 (proved limit; the solver gives .14580 at $T=120$) |
| .3 | .1362 |
| .375 | .1265 |
| .4 | .1225 |
| .5 | .1102 |

**Cross-check with `B3_ALPHA_GAP.md`.** That file is by another agent; I read it and did not edit it. It proves the i.i.d. envelope for $r^\ast<r\le r_A$ and $\alpha\in(1/4,1/2]$. In its notation (values in units of $u$), my vertex slopes at $(0.8,0.1)$ are:
- $Z=1+r+r^2+gr=2.952$, which gives $4.1984$ in absolute terms;
- $2W-Z=2.86528$, which gives $4.0751$, with $W=1+r^2+h(1+gr^2)=2.90864$.

That is exactly its regime-R3 formula $H$, evaluated just above $r_A$, so the two accounts **agree** at this cell.

Its i.i.d. proof (Lemmas 1L–2L, §3–4 there) does not appear to use $r\le r_A$; the restriction there comes from the adaptive side ($3v_1$). If its regimes stay exhaustive for $r>r_A$, then $\lim\rho_\Gamma=1-\alpha\Sigma^A/G_I(\alpha)$, with $G_I$ taken from its $H$ (in that file's normalisation), for $r>r_A$ and $\alpha\in(1/4,1/2]$. I have **not** verified that extension **[C]**.

## 5. What is not proved / caveats

- **$\alpha>1/4$:** the i.i.d. side is not proved (§4(c)).
- **$\alpha>1/2$:** neither side is computed.
- **Inherited lemmas.** The proof depends on Lemmas 1–4 of `B3_PROOF_ATTEMPT.md`, which have already been checked independently. The only new ingredients are Lemma 6, Lemma 7 (which reuses the unforced $x<0$ cases of Lemma 3) and Plans I and II.
- **Finite-$T$ behaviour.** Only the limit and the uniform-in-$T$ upper bound are proved. Convergence is slow for $r$ near 1, roughly $r^{T/3}$.
- **Paper's 5-digit value.** At $\eta=9/10$ the table's $T=150$ value 0.14568 differs from the limit 0.145659 by $2\times10^{-5}$. About $7\times10^{-6}$ of that is finite $T$ (recursion at $T=150$: 0.145666); the rest is the solver gap in §4(b).

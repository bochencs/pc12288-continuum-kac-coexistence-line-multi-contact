# Finite multiple contacts without a symmetry

This extends the [common proof](PROOF-12288.md), referred to as A, to any finite contact set. We give details of the stability argument with the full microscopic background. The distinction between small and large contours and the auxiliary numerical gas follow the classical Zahradník argument, in particular [Biskup, Borgs, Chayes and Kotecký, Theorem 4.2 and (4.31)–(4.36)](https://arxiv.org/pdf/math-ph/0312041). Nonnegative activities permit a direct partition-function comparison.

**Theorem.** Keep the microscopic hypotheses of A. Replace the two contacts in A(1) by any finite set
\[
                    M=\{m_1<\cdots<m_k\},\qquad k\ge2 .
\]
For each fixed $\rho_0\in(m_1,m_k)\setminus M$ and all sufficiently large $R$, there is a chemical potential $\lambda_R\to\lambda_*$ admitting two translation-invariant DLR states. The distance from their respective intensities to $M\cap(-\infty,\rho_0)$ and $M\cap(\rho_0,\infty)$ tends to zero. Both can be chosen translation ergodic. Thus there is a jump crossing the chosen gap in the thermodynamic equation of state. We do not assert that every member of a multiple contact is attained.

## 1. Uniform constants

Take $D$ to be the smallest spacing of contacts. For each $c\in M$ construct A's map on the two sides independently. On a side with another contact use the projection on the first third of the distance to the nearest other contact on that side, taper to $c$ in the second third, and stay at $c$ thereafter. On a side with no other contact project throughout that side. Take all radii of the image intervals less than $D/100$ and use the same small margin and fine label-cube mesh for all contacts.

All estimates of A §§2–4 hold. In A(9), use $|c'-c|$ for the distance to the chosen other label. For profiles with $F_c(s)\ne c$ on that side, the distance along the side is at most two thirds of the distance to its nearest other contact. Hence $|w_c(s)-(c'-c)|$ is bounded below by $D/4$ even allowing the error in the cell mean. The zero set of $H_c$ is now the image interval together with every other contact. The values of $w_c$ on these parts are distinct constants, so the compactness argument for $*$ still works. Use the minimum of the resulting finitely many defect costs. In particular for any type-$c$ contour,
\[
          I^0_S(u)-I^0_S(F_c(u))\ge a V |S|,
          \qquad a>0,                                                \tag{M1}
\]
and this drop separately bounds the sum of the $A_i^c$ on $S$. Its left term alone is at least $aV|S|$ since the transformed cost is nonnegative.

## 2. Truncate the actual ratios

Use the physical weights $W_\Gamma$ in A(16) with physical diluted interiors of the indicated types, and define
\[
             W^{\rm cut}_\Gamma=\min(W_\Gamma,e^{-\beta bV|S|}),
                     \quad 0<b<a/16 .
\]
This differs from A(18), where the interior factors were themselves truncated. All physical ratios exist before the cutoff is applied, by the safe lower bounds. For fixed $R$ and a bounded range of the chemical potential they are continuous uniformly in each fixed contour's exterior. Use A(17) with these cutoff weights. The gas again gives an inside-only connected interaction with A(19). Pointwise positivity means that for each type and domain the physical partition function is at least the cutoff one. This includes the free gradient version with no interaction across the domain boundary, taking the same diluted constraint on the inner rim (using formal outside labels).

Let $p_c$ be the cutoff pressure, $P=\max_c p_c$, and $\delta_c=P-p_c$. These functions are continuous in $t$ at fixed large $R$ by A §6. Along any $t=t_R\to0$ they all satisfy $p_c=p_*+o(1)$. For either of the groups $c<\rho_0$ and $c>\rho_0$, take the maximum pressure within the group. At a negative $t$ tending to zero sufficiently slowly the lower group wins, and at positive $t$ the upper one wins. This follows from the bound $|p_c-p_*-ct|\le (D/10)|t|+o(1)$. Use a crossing of the two maxima, so the common pressure is $P$ and at least one type from each group satisfies $\delta_c=0$. In the rest of the proof work along this sequence.

## 3. Inductive estimate

Write $Z_A^{c,\mathrm{phys},f}$ for the physical diluted integral with the free gradient convention on a finite domain with connected complement. We prove for all $c$ that
\[
 \beta^{-1}\log Z_A^{c,\mathrm{phys},f}
                           \le PV|A|+\epsilon_R V|\partial A|,          \tag{M2}
\]
where $\epsilon_R\to0$ is chosen large enough to dominate all cutoff surface constants from A(13) divided by $V$. In addition all physical contours of a type with $\delta_c=0$ will satisfy the cutoff. Call a contour of type $c$ small when
\[
                           \delta_c |C_\Gamma|\le a|S|/4,              \tag{M3}
\]
where $C_\Gamma$ denotes its filled support. Otherwise call it large.

Assume (M2) for all smaller domains, and consider a contour whose filled volume is at most $|A|$. Each interior is a smaller domain with connected complement. For a small contour repeat A Lemma 5 on the physical ratio as follows.

* Leave the same-type physical interiors fixed on the two sides. Their actual inside measures with the diluted constraint but without the crossing terms agree. Each neighboring rim is of type $c$.
* In every other interior on the numerator side discard crossing gradients, bound negative residuals and reference terms as in A, then apply (M2). For the denominator, first bound below by the cutoff integral in the same hole by positivity. This is the pure type-$c$ background with its inside interaction $U^c$ and ordinary physical crossing terms. Use A(11), A(13) and Jensen after the safe support replacement exactly as before.

The only new bulk loss is at most $\delta_c V|C_\Gamma|$. All boundary losses including $\epsilon_R V\sum_j|\partial D_j|$ are $o(V)|S|$. Thus by (M1), A(9), A(10) and (M3),
\[
 \beta^{-1}\log W_\Gamma
        \le -\tfrac{3a}4 V|S|+\delta_c V|C_\Gamma|+o(V)|S|
        \le -\tfrac a3 V|S| .                                        \tag{M4}
\]
In particular the cutoff does not change any small contour.

For an arbitrary contour we have the separate uniform estimate
\[
 \beta^{-1}\log N_\Gamma(q_E)
                   \le PV |C_\Gamma|-\tfrac a2 V |S|.                \tag{M5}
\]
Drop all crossing gradients from $S$ to its complement, and use (M2) in **all** interiors, with total surface error $o(V)|S|$. The support alone costs $aV|S|$ above its common baseline by (M1). Use A(5), $t_R=o(1)$ and $p_*-P=o(1)$. This proves (M5).

## 4. The free integral and the numerical gas

Apply the exact physical gas identity A(17) to $A$ with the free gradient convention. In the resulting **auxiliary family** mark the outermost among its large contours. These are not necessarily outermost among all contours. Denote the family of marked contours by $\mathcal M$ and put
\[
                      F=A\setminus\bigcup_{\Gamma\in\mathcal M} C_\Gamma .
\]
Every auxiliary contour not marked and not inside a marked filled support is small. Its entire closed support neighborhood lies in $F$ by nonadjacency. In particular its weight uses only the variables on $F$, even when it surrounds a marked contour. Fixing the marked family and the variables on $F$, sum over all interior auxiliary families of each marked contour and integrate its filled support. This replaces $W_\Gamma D_\Gamma$ by $N_\Gamma$ with the given exterior, exactly as in A(16)–(17). Only ratios for regions of strictly smaller size are needed in each interior.

Use (M5) on these integrals. The remaining small-family factor is at most the entire cutoff gas in $F$ by (M4) and positivity. The latter is defined by summing over $N(S)\subset F$ without a filled-support requirement in $F$. Hence the inside-only identity A(19) applies even though $F$ may have holes. The remaining background integral is bounded above by the cutoff free integral on $F$, to which A(13) applies. Because $|\partial F|\le|\partial A|+3^d\sum_{\mathcal M}|S|$, the desired right hand side of (M2), exponentiated with $\beta$, bounds the physical partition function up to the factor
\[
      \sum_{\mathcal M}
            e^{-\beta V\delta_c |F|}
               \prod_{\Gamma\in\mathcal M} e^{-\beta a V |S|/3}.       \tag{M6}
\]
Here $R$ is sufficiently large that $3^d\epsilon_R\le a/6$. Sum over all nonnested, mutually compatible large contours with $N(S)\subset A$, including the empty choice.

Here is a short normalization argument proving that (M6) is at most one. If $\delta_c=0$ there are no large contours. Otherwise assign every large contour of type $c$ numerical weight
\[
                    v_\Gamma=e^{-\beta a V |S|/6}
\]
and form the ordinary gas $Y_A$ with nesting allowed, still using only $N(S)\subset A$. Let $s_R$ be the supremum over cells of the sum of numerical weights for contours whose closed support neighborhoods contain that cell. A large contour has
\[
 \delta_c(2|S|+1)^d\ge\delta_c |C_\Gamma|>a|S|/4 .
\]
Consequently by exponential counting
\[
 s_R\le C\exp[-c_0 V\max(1,\delta_c^{-1/(d-1)})]
                 \le\min(\beta V\delta_c,\ \beta aV/6)
\]
for large $R$, uniformly even as $\delta_c$ tends to zero.

For a specified exterior family $\mathcal M$ of this numerical gas, its total probability is
\[
     \frac{\prod_{\Gamma\in\mathcal M}v_\Gamma
                       \prod_{D\ {\rm interior}}Y_D}{Y_A}.
\]
All polymers of $Y_A$ not wholly allowed in some such interior have closed neighborhoods meeting $F$ or one of the marked supports. Ignore all their compatibility constraints and sum them independently. This gives
\[
                  Y_A \le \exp\{s_R(|F|+\sum_{\mathcal M}|S|)\}
                               \prod_{D\ {\rm interior}}Y_D.
\]
Thus the stated probability dominates the corresponding summand of (M6). Summing proves (M2). This induction starts with an empty domain and the boundary constant in (M2) does not grow. The estimates were uniform in filled volume. In particular (M4) holds for every contour of a maximizing type.

## 5. Translationally ergodic states

Choose a maximizing type $c$ on each side of $\rho_0$. Its physical weights coincide with the cutoff weights at **every** size, because all its contours are small. The proof of A §7 applies to that type, including the coupling outside filled supports. In a stationary macrocell limit the normalized mean absolute discrepancy of the count in a macrocell from $c$ tends to zero. More precisely
\[
                         V^{-1}\mathbb E\int_{Q_i}|u-c|=o(1)
\]
by A(11), (22) and boundedness. The constants can be chosen uniformly over the finite set of types. For a translated cube of the same side $L$, use the fine cubes it contains, lying in at most $2^d$ macrocells. The remaining strip of thickness $O(h)$ costs $O(h/L)$ in normalized count. Thus after averaging translations the resulting translation-invariant Gibbs measure still satisfies
\[
                        \mathbb E |N_{Q_0}/V-c|=o(1).
\]
Minimize this bounded local affine functional on the compact convex set of translation-invariant Gibbs measures for the actual interaction at $\lambda_R$. An extreme point of the minimizing face is translation ergodic as in A §7. Its intensity differs from the chosen $c$ by $o(1)$ by Jensen's inequality. Apply this to both choices. This proves the theorem.


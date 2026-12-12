# Four isolated periodic orbits of one reversible trimolecular network

AlphaBetaGammaChi with Codex. Independent construction for the planar chemical Hilbert numbers problem. No priority or optimality claim. The interval [4,4] counts the four cycles certified here. It is a lower bound on the number present, with no assertion that there are no other orbits.

Run `python3 -I run.py` with assertions enabled. The only inputs are the exact rates and coordinate transformation at the bottom of run.py. Do not round the rates. There is no parameter limit or numerical integration in this proof.

## Network

A row [(i,j),(k,l),rate] contributes rate times x^i y^j times (k-i,l-j) to (x',y'). The script checks that all 90 directed edges between distinct complexes of total order at most three occur, with positive rational rates. There are ten complexes, including the zero complex. Hence every reaction has its reverse, without assuming detailed balance. This establishes membership in W(3) and M(3).

Use x=1+u, y=w(1-(v+a u)/b), with a,b,w as printed in the program. The script reconstructs both polynomials from the reaction list and transforms them by the chain rule. It checks zero constant terms and the linear part (lambda u-v, u+lambda v). Let P,Q be the nonlinear parts and r²=u²+v². Put delta=10^(-14), R=5 delta. The checked inequalities R<1 and (1+|a|)R<b ensure positivity in the closed disk of radius R. The sum over P and Q of absolute monomial coefficients times R^(degree-1) is below 1/2, so
theta'=1+(u Q-v P)/r² > 1/2 for 0<r<=R.

## Five transverse barriers

The checker constructs a polynomial H=r²+H_3+...+H_10 in homogeneous parts. For convenience it solves homological linear systems at lambda=0 to select the coefficients. **The verification then differentiates the entire polynomial against the actual perturbed vector field.** No focus theorem or correctness assumption on the coefficient-selection algorithm is needed. Let || || be the sum of absolute coefficients. The checked sum of d ||H_d|| R^(d-2) for d=3,...,10 is below 1/10000. Hence
(1-1/10000)r² <= H <= (1+1/10000)r²
and the radial derivative is at least (2-1/10000)r. In the disk the levels H=L delta² for L=1/4,2,6,12,20 are nested analytic simple closed curves, graphs of positive radius over angle.

Compute the exact residual E=grad H dot (u',v') - B(r²), with B(t)=2 lambda t + sum_{j=1}^4 V_j t^(j+1). This retains every term through degree twelve, including all linear perturbation effects. Bound |E| by the sum of absolute coefficients times R to their total degrees. On each level t lies between L delta²/(1+1/10000) and L delta²/(1-1/10000). For the respective signs +,-,+,-,+ the sum of termwise lower bounds for signed B on that interval strictly exceeds the uniform error. The program checks all these inequalities with fractions. The reported integer ratios round down.

## Why this proves isolation

In each of the four closed annuli between consecutive levels choose forward time for signs (+,-) and backward time for (-,+). Both boundaries then point strictly inward. The compact annulus is invariant in that time direction. Angular speed has constant sign and magnitude above 1/2, giving a full-turn return map on the positive u-axis segment in time at most 4 pi. The endpoints return strictly inside, so the displacement has opposite signs there. There is an interior fixed point by continuity. Analytic dependence of polynomial flows and transversality give a real analytic return map on the interior, also directly seen by taking angle as independent variable. The displacement is not identically zero by the strict endpoint signs and continuity. Its interior zeros are isolated. The scalar return map is increasing by uniqueness, excluding higher-period points. Hence each interior fixed point yields an isolated periodic orbit, also for the original time direction. The four annuli have disjoint interiors and no periodic orbit touches a boundary. This proves at least four distinct limit cycles in the open positive quadrant.

## Discovery vs verification

The rates were found by a constrained numerical search near a degenerate focus, followed by high-precision rational tuning targeting a radial derivative proportional to t times the product of t-j² delta² for j=1,...,4. The actual rational rates are fixed. Only the resulting exact inequalities matter. These extremely small cycles constitute a mathematical example, not a prediction of experimentally resolvable oscillations.

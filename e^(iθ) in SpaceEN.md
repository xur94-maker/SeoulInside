# e^(iθ) in Space

Standing e^(iθ) up in space: a rotating plate defined by a normal and a position

Part 1: Definitions (definitions · propositions · standard results) / Part 2: Commentary and applications (intuition · hand calculation · numerics · simulation)

## 0. Scope of This Document

This document writes down, in the form of definitions and properties, a method for carrying a point moving on the complex plane over to an object in three-dimensional space. It does not claim a new theory. Every concept used is already known: the parametrization of a circle in 3D, the perifocal frame of an orbital plane, the polar form of a complex number, and conservation of angular momentum. All this document does is line them up as a single list of definitions.

Part 1 is the definitions part. Definitions are numbered from 1, and propositions are numbered separately from 1. Proofs are kept short; standard results are stated without proof and marked as such. Part 2 restates the same content through intuition, hand calculation, numerics, and simulation methods. Every formula in Part 2 follows from the definitions and propositions of Part 1.

The astronomical figures were checked against public sources (listed at the end of the document). What was verified is as follows. Choosing (Ω, ι, ω) at random, I checked orthonormality, e₁ × e₂ = n, and n × e₁ = e₂ (errors on the order of 10⁻¹⁵). On a Kepler orbit with e = 0.0549, I checked R(θ), dθ/dt = h/R², and the relation between tan(θ/2) and tan(E/2). I checked n × e₁ = e₂ in Example 1.

# Part 1. Definitions

## 1. Notation and Conventions

- Space is ℝ³; the dot product is written ·, the cross product ×. The coordinate system is right-handed.
- A unit vector is a vector of length 1. Angles are in radians.
- The imaginary unit is i. e^(…) is the exponential function, and is distinguished from the eccentricity e by context. e₁ and e₂ are vectors.
- The positive direction of rotation is counterclockwise when viewed from the tip of the normal n looking down.
- Symbols: a is the semi-major axis, e the eccentricity, ι the orbital inclination, Ω the longitude of the ascending node, ω the argument of perihelion, ν the mean motion, h the specific angular momentum, and μ the GM of the central body.

## 2. Definitions

**Definition 1 (Polar form).** A complex number z is written z = R e^(iθ) = R (cos θ + i sin θ). Here R ≥ 0 is the distance and θ is the angle measured from the real axis.

**Definition 2 (Plate).** A plate Π is determined by three data (c, n, e₁).

- c ∈ ℝ³: the position vector (the reference point of the plate, the origin of the polar coordinates on the plate. For an elliptical orbit it is not the geometric center of the ellipse but the focus, that is, the position of the central body.)
- n ∈ ℝ³: the normal vector, |n| = 1
- e₁ ∈ ℝ³: the reference direction, |e₁| = 1 and n · e₁ = 0

Set e₂ := n × e₁. Then (e₁, e₂, n) is a right-handed orthonormal basis. The plate is the point set { c + x e₁ + y e₂ : x, y ∈ ℝ }.

**Definition 3 (Coordinate map).** Define Φ : ℂ → ℝ³ by Φ(x + iy) = c + x e₁ + y e₂. It sends a point of the complex plane to a point on the plate.

**Definition 4 (Position of a point on the plate).** For a distance R and an angle θ, define:

- p(R, θ) := Φ(R e^(iθ)) = c + R (cos θ e₁ + sin θ e₂)

The plate data together with (R, θ), that is (c, n, e₁, R, θ), is called a rotation state. A rotation state consists of five components. The five is the number of groups of data; the degrees of freedom are counted in Proposition 7.

**Definition 5 (Polar unit vectors on the plate).** Let ê\_r(θ) := cos θ e₁ + sin θ e₂ and ê\_θ(θ) := −sin θ e₁ + cos θ e₂. Then ê\_θ = n × ê\_r and p = c + R ê\_r.

**Definition 6 (Motion).** Making some or all of the five components of a rotation state functions of time t is called a motion. Depending on which components are opened up as functions, it is called as follows.

- Only θ(t) varies: uniform or non-uniform rotation on the plate
- θ(t) and R(t) vary: general motion on the plate (an orbit)
- n(t) and e₁(t) vary: change of the plate's orientation (precession, etc.)
- c(t) varies: translation of the whole plate

## 3. Properties

**Proposition 1.** |p − c| = R.

Proof. Since e₁ and e₂ are orthonormal, |cos θ e₁ + sin θ e₂|² = cos² θ + sin² θ = 1.

**Proposition 2.** (p − c) · n = 0. That is, p lies on the plate.

Proof. e₁ · n = e₂ · n = 0.

**Proposition 3 (Isometry).** |Φ(z₁) − Φ(z₂)| = |z₁ − z₂|.

Proof. Φ(z₁) − Φ(z₂) = (x₁ − x₂) e₁ + (y₁ − y₂) e₂, and since e₁, e₂ are orthonormal, its magnitude is √((x₁ − x₂)² + (y₁ − y₂)²).

**Proposition 4 (A complex rotation is a rotation about n).** For a real φ and a complex number z, the following holds.

- Φ(e^(iφ) z) − c = cos φ (Φ(z) − c) + sin φ n × (Φ(z) − c)

That is, multiplying z by e^(iφ) amounts, in space, to rotating the vector Φ(z) − c by φ about n.

Proof. If z = x + iy, then e^(iφ) z = (x cos φ − y sin φ) + i (x sin φ + y cos φ). Hence Φ(e^(iφ) z) − c = (x cos φ − y sin φ) e₁ + (x sin φ + y cos φ) e₂ = cos φ (x e₁ + y e₂) + sin φ (x e₂ − y e₁). On the other hand, n × e₁ = e₂ and n × e₂ = n × (n × e₁) = −e₁, so n × (x e₁ + y e₂) = x e₂ − y e₁.

Corollary. If φ = 90°, then Φ(iz) − c = n × (Φ(z) − c). In this construction, multiplying by the imaginary unit i is the same as taking n × (·) in space. The "e^(iθ) in space" of this document's title refers to this formula.

**Proposition 5 (Choice of reference direction).** If e₁ is replaced by e₁' = cos α e₁ + sin α e₂, then e₂' = n × e₁' = cos α e₂ − sin α e₁, and the same point is represented by the angle θ' = θ − α.

Proof. cos θ' e₁' + sin θ' e₂' = (cos θ' cos α − sin θ' sin α) e₁ + (cos θ' sin α + sin θ' cos α) e₂ = cos(θ' + α) e₁ + sin(θ' + α) e₂. For this to equal cos θ e₁ + sin θ e₂, we need θ' + α = θ.

Interpretation. Choosing the reference direction is the same as choosing the zero of the angle θ.

**Proposition 6 (Sign of the normal).** If n is replaced by −n with e₁ unchanged, then e₂ becomes −e₂, and the same point is represented by the angle θ' = −θ.

Proof. For cos θ' e₁ + sin θ' (−e₂) = cos θ e₁ + sin θ e₂ we need θ' = −θ.

Interpretation. The sign of the normal fixes the direction of rotation. That is why it is fixed by convention using the right-hand rule.

**Proposition 7 (Degrees of freedom).** The orientation (n, e₁) of the plate has 3 degrees of freedom, the position c has 3, and the point (R, θ) has 2. The total is 8.

Proof. n is a point on the unit sphere, so it has 2 degrees of freedom. e₁ is a point on the unit circle in the plane perpendicular to n, which adds 1. Choosing the basis (e₁, e₂, n) is the same as choosing one 3D rotation, which has 3 degrees of freedom.

**Proposition 8 (Velocity when the plate is fixed).** If c, n, e₁ are constant, then dp/dt = Ṙ ê\_r + R θ̇ ê\_θ.

Proof. dê\_r/dθ = ê\_θ.

**Proposition 9 (Velocity when the plate's orientation changes).** Suppose n(t), e₁(t) vary and c(t) also varies. Let Ω\_f be the instantaneous angular velocity of the basis (e₁, e₂, n), that is, ė₁ = Ω\_f × e₁ and ė₂ = Ω\_f × e₂. Then the following holds.

- dp/dt = ċ + Ṙ ê\_r + R θ̇ ê\_θ + Ω\_f × (R ê\_r)

Proof. Differentiating p − c = R (cos θ e₁ + sin θ e₂) gives, in addition to the velocity Ṙ ê\_r + R θ̇ ê\_θ seen from the plate, the term arising from the rotation of the basis, R (cos θ ė₁ + sin θ ė₂) = Ω\_f × R ê\_r. To this is added the change ċ of c.

Interpretation. Proposition 8 is the case ċ = 0, Ω\_f = 0 of this formula.

**Proposition 10 (SO(3) and SE(3) viewpoint).** Q := [e₁ e₂ n] is the 3×3 matrix whose columns are e₁, e₂, n, and it is an element of SO(3). Then Φ(x + iy) = c + Q (x, y, 0)ᵀ. A plate is the same as an element (c, Q) of SE(3), and the 3 + 3 degrees of freedom of Proposition 7 agree with the dimension 6 of SE(3).

Proof. By Definition 2, (e₁, e₂, n) is a right-handed orthonormal basis, so Q is an orthogonal matrix with det Q = 1. The rest is Definition 3 written in matrix form.

## 4. Use of Standard Results (without proof)

Below are known results about (R, θ) within the plate. They are not proved in this document.

**4-1. Ellipse.** An elliptical orbit with semi-major axis a and eccentricity e is, in terms of the angle θ measured from perihelion (the true anomaly), as follows.

- R(θ) = a (1 − e²) / (1 + e cos θ)

At perihelion (θ = 0), R = a(1 − e); at aphelion (θ = π), R = a(1 + e). If e = 0, R = a is constant and the orbit is a circle. In this case the plate's reference direction e₁ is taken toward perihelion, and c is the focus (the central body).

**4-2. Conservation of angular momentum.** In motion under a central force only, the following quantity is constant.

- R² dθ/dt = h

This is Kepler's second law. In the two-body problem, h = √(μ a (1 − e²)), where μ is the GM of the central body. Therefore dθ/dt = h / R². Once R is fixed, the rate of change of θ is fixed. The shape of the orbit, that is, the relation between R and θ, comes from 4-1, and h determines at what speed that orbit is traversed in time.

**4-3. Kepler's equation.** For the mean motion ν = √(μ / a³), the mean anomaly M = ν t, and the eccentric anomaly E, the following hold.

- M = E − e sin E
- R = a (1 − e cos E)

This equation for E cannot be solved in closed form, so E is found numerically.

**4-4. From the eccentric anomaly to the true anomaly.** From E in 4-3, θ is obtained as follows.

- tan(θ/2) = √((1 + e)/(1 − e)) tan(E/2)
- In numerical computation, using θ = atan2(√(1 − e²) sin E, cos E − e) avoids branch problems.

So values are fixed in the order t → M → E → (R, θ). Putting this result into Definition 4, the position in space is:

- p(t) = c + R(t) (cos θ(t) e₁ + sin θ(t) e₂)

## 5. Determining the Plate from Orbital Elements (standard transformation)

**Definition 7 (Plate of the orbital plane).** From the orbital elements (Ω, ι, ω), the plate's n and e₁ are determined as follows. The reference plane is the xy-plane and the reference direction is the x-axis.

- Ω: longitude of the ascending node, ι: orbital inclination, ω: argument of perihelion
- n = (sin Ω sin ι, −cos Ω sin ι, cos ι)
- e₁ = (cos Ω cos ω − sin Ω sin ω cos ι, sin Ω cos ω + cos Ω sin ω cos ι, sin ω sin ι)
- e₂ = n × e₁ = (−cos Ω sin ω − sin Ω cos ω cos ι, −sin Ω sin ω + cos Ω cos ω cos ι, cos ω sin ι)

This transformation is the standard formula that fixes the perifocal frame (PQW). It is not proved in this document, but it was checked numerically. Two cases that can be checked by direct calculation are:

- If ι = 0, then n = (0, 0, 1) and e₁ = (cos(Ω + ω), sin(Ω + ω), 0).
- If ι = 90°, Ω = 0, ω = 0, then n = (0, −1, 0), e₁ = (1, 0, 0), e₂ = (0, 0, 1).

The degrees of freedom agree. (Ω, ι) fix n (2 degrees of freedom) and ω fixes e₁ (1 degree of freedom). This matches the 3 degrees of freedom of the plate's orientation in Proposition 7.

Singular points. If ι = 0, Ω and ω are not determined separately; only Ω + ω is meaningful (the Earth's orbit in the ecliptic plane is this case). If ι = π, only Ω − ω is meaningful. In this case, the orientation of the plate merely fails to have a unique representation by (Ω, ι, ω); the plate (n, e₁) itself is well defined.

## 6. An Example with a Changing Normal

**Example 1 (A normal tracing a cone).** For a constant α and a function of time φ(t), set:

- n(t) = (sin α cos φ, sin α sin φ, cos α)
- e₁(t) = (cos α cos φ, cos α sin φ, −sin α)
- e₂(t) = n × e₁ = (−sin φ, cos φ, 0)

Check. n · e₁ = sin α cos α cos² φ + sin α cos α sin² φ − sin α cos α = 0, and |e₁|² = cos² α (cos² φ + sin² φ) + sin² α = 1. A point on the plate is p = c + R (cos θ e₁(t) + sin θ e₂(t)).

Angular velocity of the basis. The derivative of e₂ is ė₂ = φ̇ (−cos φ, −sin φ, 0) = φ̇ ẑ × e₂. The instantaneous angular velocity of this basis is Ω\_f = φ̇ ẑ, and its component along the normal is φ̇ ẑ · n = φ̇ cos α. Therefore the angle θ with respect to this basis is not the pure spin angle relative to an inertial reference, but a value whose rate is off by φ̇ cos α. The velocity is computed with Proposition 9.

Here e₁(t) is a convention chosen so that it moves together with the normal. How to match it to the reference direction of an actual rigid body must be decided separately. For the Earth, φ̇ is about 10⁻⁷ times θ̇, so this discrepancy is negligible. Earth's precession is clockwise (retrograde) when viewed from the north of the sky, so if φ is measured counterclockwise, then φ̇ < 0.

## 7. Hierarchy

**Definition 8 (Hierarchy).** Take the reference point of a plate Π\_B to be a point on another plate Π\_A. If c\_B(t) = p\_A(t), then:

- p\_B(t) = p\_A(t) + R\_B(t) (cos θ\_B(t) e₁\_B + sin θ\_B(t) e₂\_B)

Repeating this, hierarchies of three or more levels are defined in the same way. In this definition only the position is inherited. The orientation (n\_B, e₁\_B) of Π\_B is independent of the orientation of Π\_A and is given separately with respect to a common reference plane. This differs from a hierarchy that also composes the parent's orientation, like a robot arm (Q\_B = Q\_A Q'\_B).

**Example 2 (Sun, Earth, Moon).** The reference point of Π\_Earth is taken to be the position of the Sun, and the reference point of Π\_Moon is taken to be the Earth's position p\_Earth(t). This is a hierarchical two-body model in which each plate is approximated as a two-body problem. The normal and reference direction of the Moon's plate are fixed by the orbital elements (Ω, ι, ω) with respect to the ecliptic plane. Strictly, the Earth and the Moon both orbit the Earth–Moon barycenter, but since the barycenter lies inside the Earth at about 4,670 km from its center (about 73% of the Earth's radius), this approximation is used.

**Example 3 (Tidal locking).** If the Moon's spin angle θ\_spin(t) is related to the mean anomaly M(t) by θ\_spin ≈ M + constant, the same face of the Moon points toward the Earth. Since the spin is uniform and the true anomaly θ\_orbit is not uniform, θ\_spin = θ\_orbit + constant does not hold exactly. θ\_orbit − M is, to first order in e, 2e sin M (for the Moon, e ≈ 0.0549, so at most about 6.3°), and this difference is the main part of the libration in longitude. The maximum amplitude of the observed libration in longitude is known to be about 7.9°, and the difference from the first-order term of 6.3° comes from higher-order terms and other contributions. Also, the Moon's spin axis does not coincide exactly with the normal of its orbital plane. The spin axis is tilted about 6.7° from the orbit normal and about 1.54° from the ecliptic normal, so the normals of the spin plate and the orbit plate differ. The constant corresponds to the choice of angular zero, by Proposition 5.

## 8. Limitations and Prior Concepts

- Up to the two-body problem, R(t) is obtained from the standard results above. For three or more bodies no general closed-form solution exists, so R(t) is obtained by numerical integration. Even then, the representation of a point on a plate in Definition 4 is used as is.
- The construction above is a Kepler approximation. With perturbations, n and e₁ change with time. For example, the ascending node of the Moon's orbit is known to regress with a period of about 18.6 years. This corresponds to "n(t), e₁(t) vary" in Definition 6, but it is not treated in this document.
- Prior concepts include the parametrization of a circle in 3D, c + R cos t u + R sin t v (with u, v orthonormal), the perifocal frame (PQW), and rotation on the complex plane. Definitions 2 to 4 of this document write the same content in different notation.

## 9. List of Definitions and Properties

- Definition 1 Polar form: z = R e^(iθ)
- Definition 2 Plate: (c, n, e₁), e₂ = n × e₁
- Definition 3 Coordinate map: Φ(x + iy) = c + x e₁ + y e₂
- Definition 4 Point on the plate: p = c + R (cos θ e₁ + sin θ e₂)
- Definition 5 Polar unit vectors: ê\_r, ê\_θ
- Definition 6 Motion: making some of the five components functions of time
- Definition 7 Plate from orbital elements: (Ω, ι, ω) → (n, e₁)
- Definition 8 Hierarchy: c\_B(t) = p\_A(t)
- Proposition 1 Distance R, Proposition 2 On the plate, Proposition 3 Isometry, Proposition 4 A complex rotation is a rotation about n (i = n × (·))
- Proposition 5 Choice of reference direction is choice of the zero of θ, Proposition 6 Sign of the normal is the direction of rotation
- Proposition 7 Degrees of freedom 3 + 3 + 2 = 8, Proposition 8 Velocity of a fixed plate
- Proposition 9 Velocity of a plate whose orientation changes, Proposition 10 SO(3)/SE(3) viewpoint

# Part 2. Commentary and Applications

Part 1 is restated through intuition, hand calculation, numerics, and simulation methods. The same things are said repeatedly from slightly different angles, and a one-line summary is attached at the end of each section.

## 10. A Picture of a Sheet of Paper

A complex number z = x + iy is the point (x, y) on a sheet of paper (the complex plane). Writing this point with its distance R from the center and its angle θ gives z = R e^(iθ). Multiplying the point by e^(iφ) leaves the distance R unchanged and increases only the angle by φ. In particular, for φ = 90°, multiplying by i is a 90-degree rotation. i is not a mere symbol but the name of the action "rotate by 90 degrees." This sheet is not yet in space; it is just a sheet of paper.

Standing the paper up in space takes four steps.

1. There is a sheet of paper. Within it there is a reference direction (the real axis) and the direction perpendicular to it (the imaginary axis). Where it is in space and which way it faces have not yet been stated.
2. Erect a rod perpendicular to the paper, the normal n. Saying the paper is tilted is the same as saying n points in some direction. n is a point on a sphere, so it has 2 degrees of freedom. The sign of n is fixed by the right-hand rule (Proposition 6).
3. Draw a reference arrow e₁ on the paper. This is because n alone does not tell us which way θ = 0 lies within the paper (Proposition 5). Setting e₂ = n × e₁, (e₁, e₂, n) are coordinate axes attached to the paper. The degrees of freedom of the orientation are 2 + 1 = 3.
4. Attach the paper to the position vector c. The complex number z = R e^(iθ) on the plate becomes p = c + R (cos θ e₁ + sin θ e₂) in space.

And which of the five (c, n, e₁, R, θ) changes with time determines the kind of motion. If only θ changes, it is spin or a circular orbit; if R also changes, an ellipse; if n changes, precession; if c changes, translation of the whole plate.

One-line summary: fixing the plate's position c, normal n, reference direction e₁, and the point's distance R and angle θ defines a rotating state in space, and the point's position is p = c + R (cos θ e₁ + sin θ e₂).

## 11. Hand-Calculation Examples

First example. For n = (0, 0, 1), e₁ = (1, 0, 0), R = 1, θ = 90°, we get e₂ = n × e₁ = (0, 1, 0) and p − c = cos 90° e₁ + sin 90° e₂ = (0, 1, 0). On the lying-down paper (the xy-plane), the point has gone from the x-axis to the y-axis.

Second example. For n = (1, 0, 0), e₁ = (0, 1, 0), we get e₂ = n × e₁ = (0, 0, 1), and for the same R = 1, θ = 90°, p − c = (0, 0, 1). This time the paper stands in the yz-plane, and the point has gone from the y-axis direction to the z-axis direction. The formula is the same; only n and e₁ have changed.

There are two easily confused points.

- If you flip the sign of n, the sign of e₂ flips too, so the point rotates in the opposite direction.
- Fixing n alone does not fix e₁. This is because rotating the paper about n still gives the same n. That is why one more reference arrow is needed.

## 12. A Moving Normal Becomes Precession

The structure of Example 1 is the same as a spinning top. A top spins quickly about its own axis (θ), while that axis slowly traces a circle about a point above (φ). The Earth has the same structure. The Earth rotates once a day (θ), its spin axis is tilted about 23.4° (α), and that axis traces a cone over about 26,000 years (φ). Even though the time scales of the two motions differ so much, in the formula θ and φ simply change at different rates. Since φ̇ is about 10⁻⁷ times θ̇, the discrepancy of φ̇ cos α mentioned in Section 6 is negligible for the Earth. The Earth's precession is retrograde, so if φ is measured counterclockwise, φ̇ < 0.

One-line summary: opening the normal n as a function of time gives precession. The quickly changing angle θ and the slowly changing angle φ enter together in a single formula.

## 13. A Point on a Body, a Point at the End of an Arm, and Tidal Locking

The point on the plate p = c + R (cos θ e₁ + sin θ e₂) can be read in two ways. (a) It is a point on a rotating body, at distance R and angle θ from the center. (b) It is the end point of a rotational motion, that is, the tip of an arm of length R. Since the formula is the same, there is no need to distinguish the two. Saying a body spins and saying a point orbits are the same statement, that θ increases in the same formula.

An application of this is tidal locking. The Moon's orbital angle is the angle at which the Moon moves on a plate whose reference point is the Earth, and the Moon's spin angle is the angle at which a point on the surface moves on the Moon's own plate. That the Moon keeps the same face toward the Earth means that the average rates of these two are equal. The precise form is θ\_spin ≈ M + constant in Example 3, and the difference from the true anomaly is the main part of the libration in longitude (about 6.3° to first order, with an observed maximum amplitude of about 7.9°).

One-line summary: whether it is a point on a body or the tip of an arm, the formula is the same, and tidal locking is written in one line: the spin angle grows at the same rate as the mean anomaly.

## 14. From Circle to Ellipse, and Simulation

If R is held constant, the point moves on a circle. If R is turned into a function, the orbit extends from a circle to an ellipse. The circle is the special case e = 0. Near perihelion R is small, so the point moves fast; near aphelion R is large, so it moves slowly. The shape of the orbit (the relation between R and θ) comes from R(θ) = a(1 − e²)/(1 + e cos θ), and dθ/dt = h/R² determines how that orbit is traversed in time.

The procedure for directly linking time t to the values is as follows.

1. Compute M = ν t. (ν = √(μ/a³))
2. Solve Kepler's equation M = E − e sin E by Newton's method. The iteration is E ← E − (E − e sin E − M)/(1 − e cos E).
3. Compute R = a (1 − e cos E) and θ = atan2(√(1 − e²) sin E, cos E − e).
4. Compute p = c + R (cos θ e₁ + sin θ e₂).

One can also repeat θ ← θ + (h/R²)Δt. However, the simple Euler method accumulates error, so for Kepler orbits the procedure above is more accurate. This iteration makes sense for the case of three or more bodies, where forces are integrated numerically.

One-line summary: with R constant it is a circle, with R a function it is an ellipse. The relation between R and θ is set by the orbit formula, and the time allocation by R² θ̇ = h.

## 15. Tilting and Stacking Orbital Planes: A Hierarchy Table of the Solar System

An orbital plane, too, is in the end a single sheet of paper. It is enough to fix the normal n and the perihelion direction e₁, and the orbital elements (Ω, ι, ω) fix those two. If each planet has its own n, e₁, a, e, then different ellipses lying in different planes are all written as p(t) = c + R(t) (cos θ(t) e₁ + sin θ(t) e₂).

Stacking the solar system as plates gives the following.

| Plate | Reference point c | Orientation | Values |
|---|---|---|---|
| Earth's orbital plate | Sun | Ecliptic plane | e ≈ 0.0167 |
| Moon's orbital plate | Earth's position p\_Earth(t) | Tilted about 5.145° relative to the ecliptic plane | e ≈ 0.0549 |
| Earth's spin plate | Earth's position | Normal = spin axis, tilted about 23.4° (α) | θ makes one turn per day; φ takes about 26,000 years (about 25,772 years at the current rate) |
| Moon's spin plate | Moon | Normal tilted about 1.54° from the ecliptic normal and about 6.7° from the orbit normal | θ\_spin ≈ M + constant |

Each level uses the same structure one more time. The Sun–Earth–Moon system is strictly a three-body system, but if it is split into a hierarchical two-body model, with the Earth–Moon two-body problem laid on top of the Sun–Earth two-body problem, the same structure can be stacked twice and used.

Setting the reference point c of the lower plate to the position of the upper body stacks them. Even as the hierarchy deepens, the method is the same.

## 16. Summary of Limitations

Since this structure rests on the exact solution of the two-body problem, its limitations are those of the two-body problem.

- No closed-form general solution exists for three or more bodies. What disappears is the closed-form expression for R(t), not the method of writing a point on a plate as c + R (cos θ e₁ + sin θ e₂). By numerically integrating the forces, one can simulate as much as desired.
- The reason this approximation works in the solar system is that the Sun is overwhelmingly heavy. Over short times the Kepler approximation fits well; over long times the orbital elements (e, ι, Ω, ω) change slowly and the approximation drifts.
- The Moon is the most conspicuous exception. Its ascending node regresses with a period of about 18.6 years and its perigee advances with a period of about 8.85 years, so n and e₁ (that is, Ω, ι, ω) must be opened up as functions of time and corrected.

In sum, this structure is "describing a Kepler-approximation solar system in one structure"; it does not replace celestial mechanics.

## 17. Overall Summary

1. The polar form of a complex number, z = R e^(iθ), is a point moving on a sheet of paper. Rotation is multiplication by e^(iφ), and in space it is rotation about n (i = n × (·)).
2. Fixing the paper's normal n, reference direction e₁, and position c defines a rotating state in space. The point's position is p = c + R (cos θ e₁ + sin θ e₂). If the normal moves, it is precession; if c moves, it is translation of the plate.
3. Opening the distance R as a function turns a circle into an ellipse. R² θ̇ = h fixes the time allocation, and the tilt of the orbital plane is the (Ω, ι, ω) that fix n and e₁.
4. Stacked as a hierarchy, the Sun, Earth, and Moon come down to writing the same formula two or three times.

Almost no new concepts were learned. The polar form of complex numbers, conservation of angular momentum, and orbital elements are all standard undergraduate material. Connecting them into a picture of a single sheet of paper reduces to "stand the paper up, give it a position, and open one variable up as a function."

## Sources

The astronomical figures were checked against the following materials.

- Lunar orbit (inclination 5.145°, eccentricity 0.0549, nodal regression about 18.6 years, perigee precession about 8.85 years, barycenter about 4,670 km): [Orbit of the Moon (Wikipedia)](https://en.wikipedia.org/wiki/Orbit_of_the_Moon)
- The Moon's orbital elements and the 6.68° tilt of the spin axis relative to the orbit: [Moon Fact Sheet (NASA NSSDC)](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html)
- Amplitude of libration in longitude (about 7.9°) and tilt of the spin axis (1.5427° relative to the ecliptic): [Libration (Wikipedia)](https://en.wikipedia.org/wiki/Libration)
- Precession of the Earth's spin axis (about 25,772 years, retrograde) and tilt of about 23.4°: [Axial precession (Wikipedia)](https://en.wikipedia.org/wiki/Axial_precession)
- Earth's orbital eccentricity 0.0167, tilt 23.446°: [Milankovitch cycles (Wikipedia)](https://en.wikipedia.org/wiki/Milankovic_cycles)

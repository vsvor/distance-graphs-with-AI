# distance-graphs-with-AI

Are we able to improve lower estimates in the Hadwiger-Nelson problem for R^n, n=2, 3, 4, 5, ... with latest LLMs? Certainly, in some cases they can... 

- $\chi(Q \times R) \geq 4$: [23-vertex graph](QxR_4col/) found with GPT-6 Astra. Can be verified by hand in 10 minutes. 

- $\chi(R^4) \geq 10$: [328-vertex graph](R4_10col/) found with GPT-6 Astra. Currently can be verified in ~50 hours with [Kissat](https://github.com/arminbiere/kissat) or another SAT solver.

- $\chi(S^2(r))\geq 5$, $\chi(H^2; d) \geq 5$: new 16 radii and 3 hyperbolic distances [were found](2d_const_curvature/) with GPT 6.2 Astra. 

| Graph | Vertices | Edges | Sphere radii $r$ | Hyperbolic edge length $d$ |
|---|---:|---:|---|---|
| [A](2d_const_curvature/graphs/A) | 847 | 3,639 | 0.591777554285, 0.819483856496 | 1.982220589011 |
| [B](2d_const_curvature/graphs/B) | 804 | 3,358 | 0.596374406479 | |
| [C](2d_const_curvature/graphs/C) | 170 | 685 | 0.599282391178, 0.877225039210 | |
| [D](2d_const_curvature/graphs/D) | 701 | 3,151 | 0.622869619354, 1.101484596056 | |
| [E](2d_const_curvature/graphs/E) | 536 | 2,280 | 0.847224402957 | |
| [F](2d_const_curvature/graphs/F) | 1,163 | 4,898 | 0.601049471323, 0.836949481122 | 2.898149445355 |
| [G](2d_const_curvature/graphs/G) | 576 | 2,652 | $\sqrt{5/12}=0.645497224368\ldots$ | |
| [G180](2d_const_curvature/graphs/G180) | 1,728 | 7,548 | $\sqrt{5/12}$ | |
| [H](2d_const_curvature/graphs/H) | 1,037 | 5,147 | 0.596145146214, 0.658253721503 | |
| [I](2d_const_curvature/graphs/I) | 1,977 | 9,902 | 0.619360308731 | |
| [EI762](2d_const_curvature/EI) | 762 | 2,983 | 0.627593239404, 0.853375194162 | 1.375033508816 |
| [EI621](2d_const_curvature/EI) | 621 | 2,381 | same as EI762 | same as EI762 |
| [EI408](2d_const_curvature/EI/spherical_witness_ids.txt) | 408 | 1,530 | same as EI762 | same as EI762 |

# Development of greedy algorithm and dynamic programming algorithm functions

## Task 1 — Coin Change Algorithms

We tested two ways of giving change with coins `[50, 25, 10, 5, 2, 1]`.

* **Greedy method:** always take the biggest coin first. For this coin set it always gives the correct result, and it’s super fast. The running time doesn’t depend on the size of the amount.
* **Dynamic programming method:** always finds the minimum number of coins for any coin set. It works even for unusual sets of coins, but it’s slower because it has to check all amounts up to the target.

**Takeaway:** For normal coins in a cash register, the greedy method is best — simple and fast. The dynamic programming method is useful only if the coin set is non‑standard and greedy might fail.

---

## Task 2 — Monte Carlo Integration

Estimated the area under the curve for **f(x) = x²** from 0 to 2 using the Monte Carlo method, and compared it to the exact answer.

* The Monte Carlo estimate was very close to the true value, and the true value was always inside the 95% confidence range of the estimate.
* The accuracy improved as we increased the number of random samples.
* Using `scipy.integrate.quad` gave the exact same answer, confirming that our Monte Carlo code works correctly.

**Takeaway:** For simple problems, exact math or `quad` is faster and more precise. Monte Carlo is most useful for harder problems, like higher‑dimensional integrals or complicated shapes, where exact methods are not practical.

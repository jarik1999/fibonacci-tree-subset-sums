# Fibonacci tree subset sums · MathOverflow 463359

A paper and a machine-checked Lean 4 proof for **“Splitting natural numbers into subsets with sums equal to A066258.”** The question asks how the labels of the maximal Fibonacci tree (OEIS A345253) can be grouped to give the Fibonacci products in OEIS A066258. [Original question](https://mathoverflow.net/questions/463359/splitting-natural-numbers-into-subsets-with-sums-equal-to-a066258) · [A345253](https://oeis.org/A345253) · [A066258](https://oeis.org/A066258)

**[Read the paper (PDF)](paper/fibonacci-tree-subset-sums.pdf)** · [Lean proof](proofs/mo-463359.lean) · [Exact formal statement](OMAStatements/S_mo_463359.lean) · [LaTeX source](paper/fibonacci-tree-subset-sums.tex)

CydeWeys posted an earlier Lean proof on 29 November 2026. This repository presents an independent proof developed for @jarik1999 with OpenAI Codex on 1 December 2026. We rechecked both files locally against the same statement with the Left to Solve checker. The project closed the earlier proof PR while its statement was awaiting merge. [Earlier proof](https://github.com/lefttosolve2/open-math-agents/pull/104019) · [Closure notice](https://github.com/lefttosolve2/open-math-agents/pull/104019#issuecomment-7281396520) · [Statement PR](https://github.com/lefttosolve2/open-math-agents/pull/103909)

The Lean proof here is **62.96% shorter** than the November 29 proof by the project’s counting rule (11,342 characters versus 30,625). The same checked file is on the submission branch of the jarik1999 fork. [Proof on the fork](https://github.com/jarik1999/open-math-agents/blob/c7f4967be66b34aa76d8bfeb183c322de7b4f15c/proofs/mo-463359.lean) · [Project counting rule](https://github.com/lefttosolve2/open-math-agents/blob/2b03d0bbb79ab21718828f3ba9dcee83d3c1316f/tools/prooflen.py)

## The result

Let $b(k)$ be the tree label at the positive binary index $k$, and let $c(m)$ be the sum prescribed in the question. For every $m\geq0$,

$$c(m)=F_m^2F_{m+1},\qquad F_0=0,\quad F_1=1.$$

Every positive index belongs to exactly one sum and appears only once in it. The formal statement sets $b(0)=0$ to include $m=0$. For example, the five indices in $c(4)$ are $6,8,9,10,11$. Their labels add to $6+7+9+10+13=45=3^2\cdot5$.

## How the proof works

Remove the leading 1 from the binary representation of an index. If the remaining word consists entirely of $r$ ones, its group is $m=2r+1$. Otherwise there are $r$ ones, then a first zero, then $d$ arbitrary bits. Its group is $m=2r+d+2$. This gives precisely the intervals in the original sums and assigns every index once. The observation about the first zero also appears in [domotorp’s comment](https://mathoverflow.net/questions/463359#comment1203214_463359).

The label algorithm reads the bits from right to left. A column with three entries can track both register sums and the number of words. Splitting the words at their first bit gives the ordinary generating function

$$\sum_{m\ge0}c(m)t^m=\frac{t(1-t)}{(1+t-t^2)(1-4t-t^2)}.$$

The paper derives this expression and checks the resulting recurrence directly for $F_m^2F_{m+1}$. The Lean file verifies the same register recurrences using polynomial identities and separately proves coverage of every positive index.

## Verify the Lean proof

With [Elan](https://github.com/leanprover/elan) installed, run the following from the repository root. The toolchain is Lean 4.33.1 and the manifest pins Mathlib to `0df444a360eaa60ab8c11dca51a86af692955474`.

```sh
lake exe cache get
lake build
```

The default target builds the proof, checks `OMA.solution` against the exact proposed theorem, and prints the axiom dependencies of both `OMA.solution` and `FibonacciSubsets.unique_positive_index`. Both report `propext`, `Classical.choice`, and `Quot.sound`. The imported statement contains the project’s original theorem placeholder. The independently proved solution has none of these placeholders as a dependency.

The statement is reproduced from CydeWeys’s [commit df726898](https://github.com/CydeWeys/open-math-agents/blob/df726898d23eaf112e8b083897472709885a4bcd/statements/mo-463359.lean). The earlier proof we checked is at [commit e3a0198c](https://github.com/CydeWeys/open-math-agents/blob/e3a0198c780ec63f1bb56ef0c84116554efc5003/proofs/mo-463359.lean). The Lean files are distributed under Apache 2.0. [License](LICENSE) · [Upstream notices](NOTICE)

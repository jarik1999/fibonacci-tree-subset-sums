import proofs.«mo-463359»

/-! Verify the solution against the original Lean target and print its axioms. -/

example : type_of% @_root_.OMA.S_mo_463359.main := _root_.OMA.solution

#print axioms OMA.solution
#print axioms FibonacciSubsets.unique_positive_index

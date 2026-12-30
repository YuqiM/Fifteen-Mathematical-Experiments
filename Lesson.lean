import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/- Small, independent calculations for the accompanying expositions.
   Arithmetic variables encode only the quantities specified in the essays. -/

namespace Torsion

theorem multiples (d k n : ℕ) (h : d ∣ n) (m : n ∣ k) : d ∣ k :=
  dvd_trans h m

theorem separation (N g r B : ℕ) (hg : g ∣ N) (hr : g ≤ r)
    (hit : N / g ≤ B) : N ≤ r * B := by
  calc
    N = g * (N / g) := (Nat.mul_div_cancel' hg).symm
    _ ≤ r * B := Nat.mul_le_mul hr hit

theorem toyThreshold : 60 / Nat.gcd 60 6 = 10 ∧ 60 / Nat.gcd 60 7 = 60 := by decide

end Torsion

namespace Torus

theorem full (w t x : ℕ) (hw : w ≤ t)
    (ha : (x : ℤ) - 1 + t - x < w) : w = t := by omega

theorem realPart (x y c : ℝ) (h : x^2 + y^2 = 1)
    (k : (c-x)^2 + y^2 = 1) (hc : 0 < c) : 2*x = c := by
  have d : c * (2*x-c) = 0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp d).resolve_left hc.ne')

theorem imaginaryPart (x y : ℝ) (hx : x^2 = 1/2)
    (h : x^2 + y^2 = 1) : y^2 = 1/2 := by linarith

end Torus

namespace Descent

theorem triangle (m n : ℤ) : (m^2-n^2)^2+(2*m*n)^2=(m^2+n^2)^2 := by ring

theorem smallerSolution (r d e m h k : ℕ) (a : m = r^2) (b : m = h^2 + k^2)
    (c : h = d^2) (f : k = e^2) : d^4 + e^4 = r^2 := by
  rw [← a, b, c, f]; ring

theorem decrease (r n : ℕ) (hr : 0 < r) (hn : 0 < n) : r < (r^2)^2+n^2 := by
  have h : r ≤ r^2 := by nlinarith
  have h' : r^2 ≤ (r^2)^2 := by nlinarith
  have : 0 < n^2 := by positivity
  omega

end Descent

namespace Blowup

theorem chart (u v t : ℚ) (hu : u ≠ 0) (h : u*t = v) : t = v/u := by
  apply (eq_div_iff hu).mpr; rw [mul_comm,h]

theorem sections (g m : ℚ) (hg : 2 ≤ g) (hm : 2 ≤ m) :
    m^2 ≤ ((2*m-1)*(g-1))^2 := by
  have h : m ≤ (2*m-1)*(g-1) := by nlinarith [mul_nonneg (show 0 ≤ 2*m-1 by linarith) (show 0 ≤ g-2 by linarith)]
  nlinarith

theorem replacePoint (r d : ℕ) (hr : 1 ≤ r) : (r^2-1+d)+1 = r^2+d := by
  have : 0 < r^2 := by positivity
  omega

end Blowup

namespace Components

def diag (a b : ℚ) (p : ℚ × ℚ) := (a*p.1,b*p.2)
theorem switch (a b : ℚ) (p : ℚ × ℚ) :
    (diag a b p.swap).swap = diag b a p := by rfl

theorem twoBases (a b u v : ℚ) (h : a ≠ b) (zero : u+v=0)
    (one : u*a+v*b=0) : u=0 ∧ v=0 := by
  have h' : u*(a-b)=0 := by linear_combination one - b * zero
  have hu := (mul_eq_zero.mp h').resolve_right (sub_ne_zero.mpr h)
  exact ⟨hu, by linarith⟩

theorem control (n : ℕ) : (4:ℕ)^n = (2^n)^2 := by
  rw [← pow_mul, Nat.mul_comm n 2, pow_mul]; norm_num

end Components

namespace Graph

theorem tests (A B C d : ℚ) (h : C=1) (k : B=d) (l : A=d^2) :
    (A,B,C)=(d^2,d,1) := by rw [h,k,l]

theorem pairing (d x y z : ℚ) : d^2*z+d*y+1*x = x+y*d+z*d^2 := by ring

theorem change (d e : ℚ) : d^2-e^2=(d-e)*(d+e) := by ring

end Graph

namespace Flip

theorem cone (a b x y : ℚ) : (a*x)*(b*y)-(a*y)*(b*x) = 0 := by ring

theorem signs (b : ℝ) (hb : 0 < b) : -2-(-2)+b*(-1)<0 ∧ 0 < -2-(-2)+b*1 := by
  constructor <;> linarith

theorem integerBudget (m n k : ℕ) (h : m+k ≤ n) : k ≤ n := by omega

end Flip

namespace Mass

theorem horizon (r v w : ℝ) (h : v+w=0) :
    r*(1-v^2+w^2)/2 = r/2 := by rw [show w = -v by linarith]; ring

theorem cancellation (r v a b u z : ℝ) :
    v*(1-v^2-2*r*u+r^2*(2*a*b+b^2))-r*b*(-2*r^2*z+2*v*r*(a-b))
    = v*(1-v^2-2*r*u+3*r^2*b^2)+2*r^3*b*z := by ring

theorem sign (v w m j : ℝ) (hv : |w| ≤ v) (hm : |j| ≤ m) : 0 ≤ v*m-w*j := by
  have h := mul_le_mul hv hm (abs_nonneg _) ((abs_nonneg _).trans hv)
  rw [← abs_mul] at h
  exact sub_nonneg.mpr ((le_abs_self _).trans h)

end Mass

namespace Plane

theorem chart (x y A B C D : ℚ) (hc : C ≠ 0) :
    ((A*x^2+B*x+C*y+D)-A*x^2-B*x-D)/C = y := by field_simp; ring

theorem input (x y : ℚ) :
    let s := y+x^2
    let t := 3*x+s^3
    ((t-s^3)/3, s-((t-s^3)/3)^2)=(x,y) := by
  dsimp; congr 1 <;> ring

theorem output (s t : ℚ) :
    let x := (t-s^3)/3
    let y := s-x^2
    (y+x^2, 3*x+(y+x^2)^3)=(s,t) := by
  dsimp; congr 1 <;> ring

end Plane

namespace Rows

theorem signPair (a b : ℝ) (ha : a^2=1) (hb : b^2=1) :
    (a+b)^2+(a-b)^2=4 := by nlinarith

theorem axes (x y : ℝ) (h : x+y=0) (n : x^2+y^2=2) : y=-x ∧ x^2=1 := by
  have hy : y = -x := by linarith
  rw [hy] at n
  exact ⟨hy, by nlinarith⟩

theorem recovered (a b c d : ℤ) : (a+b)*(c+d)+(a-b)*(c-d)=2*(a*c+b*d) := by ring

end Rows

namespace Square

theorem conjugate (j : ℤ) : -((-j)+1)=j-1 := by ring

theorem compose (a b u v j : ℤ) : a+u*(b+v*j)=(a+u*b)+(u*v)*j := by ring

theorem orderFour : 2^2 % 5 = 4 ∧ 2^4 % 5 = (1:ℕ) := by decide

end Square

namespace Clocks

theorem norm (p q : ℤ) : (p+2*q)^2-2*(p+q)^2 = -(p^2-2*q^2) := by ring

theorem stable (p q a : ℝ) (ha : a^2=2) : (p-q*a)*(p+q*a)=p^2-2*q^2 := by
  calc
    _ = p^2-q^2*a^2 := by ring
    _ = _ := by rw [ha]; ring

theorem product (q e : ℝ) : 5*q*(5*e)*(3*e) = 75*q*e^2 := by ring

end Clocks

namespace Roots

theorem substitution (m : ℝ) (k : ℕ) : (m^k)^2=(m^2)^k := by
  rw [← pow_mul, ← pow_mul, Nat.mul_comm]

theorem cost (d : ℝ) (h : d ≠ 0) (x : ℝ) : d*(x/d)=x := by field_simp

theorem golden (x : ℝ) (h : x^2=x+1) : x*(x-1)=1 := by nlinarith

end Roots

namespace Residues

theorem five (t r : ℤ) : (5*t+r)^2+1-(r^2+1)=5*(5*t^2+2*t*r) := by ring

theorem exception (n : ℕ) (h : n^2+1=5) : n=2 := by nlinarith

theorem share : (1:ℚ)/(1-2/5)/5=1/3 := by norm_num

end Residues

namespace Average

theorem split (q x : ℕ) (h : x < 2*q) : x < 1+2*q ∧ x < 2+2*q := by omega

theorem discrepancy (b c : ℝ) (h : 1 ≤ b) : 1/2 ≤ |0-c| ∨ 1/2 ≤ |b-c| := by
  by_cases k : 1/2 ≤ c
  · left; rw [zero_sub,abs_neg]; exact k.trans (le_abs_self _)
  · right; exact (show 1/2 ≤ b-c by linarith).trans (le_abs_self _)

theorem block (x n : ℝ) (h : x/4-1 ≤ n) : x/8-1/2 ≤ n/2 := by linarith

end Average

-- Audit
#print axioms Torsion.multiples
#print axioms Torsion.separation
#print axioms Torsion.toyThreshold
#print axioms Torus.full
#print axioms Torus.realPart
#print axioms Torus.imaginaryPart
#print axioms Descent.triangle
#print axioms Descent.smallerSolution
#print axioms Descent.decrease
#print axioms Blowup.chart
#print axioms Blowup.sections
#print axioms Blowup.replacePoint
#print axioms Components.switch
#print axioms Components.twoBases
#print axioms Components.control
#print axioms Graph.tests
#print axioms Graph.pairing
#print axioms Graph.change
#print axioms Flip.cone
#print axioms Flip.signs
#print axioms Flip.integerBudget
#print axioms Mass.horizon
#print axioms Mass.cancellation
#print axioms Mass.sign
#print axioms Plane.chart
#print axioms Plane.input
#print axioms Plane.output
#print axioms Rows.signPair
#print axioms Rows.axes
#print axioms Rows.recovered
#print axioms Square.conjugate
#print axioms Square.compose
#print axioms Square.orderFour
#print axioms Clocks.norm
#print axioms Clocks.stable
#print axioms Clocks.product
#print axioms Roots.substitution
#print axioms Roots.cost
#print axioms Roots.golden
#print axioms Residues.five
#print axioms Residues.exception
#print axioms Residues.share
#print axioms Average.split
#print axioms Average.discrepancy
#print axioms Average.block

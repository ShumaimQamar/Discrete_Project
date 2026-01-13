import streamlit as st
import math
import itertools
import re
import pandas as pd

# ===================== LOGIC (CLASS REMAINS SAME) =====================
class ModularCalculator:
    def __init__(self, m):
        if m <= 0: raise ValueError("Modulus m must be positive.")
        self.m = m
    def normalize(self, a): return a % self.m
    def add(self, a, b): return self.normalize(a + b)
    def subtract(self, a, b): return self.normalize(a - b)
    def multiply(self, a, b): return self.normalize(a * b)
    def power(self, base, exp):
        if self.m == 1: return 0
        return pow(self.inverse(base), abs(exp), self.m) if exp < 0 else pow(base, exp, self.m)
    def extended_gcd(self, a, b):
        if a == 0: return b, 0, 1
        gcd, x1, y1 = self.extended_gcd(b % a, a)
        return gcd, y1 - (b // a) * x1, x1
    def inverse(self, a):
        gcd, x, _ = self.extended_gcd(self.normalize(a), self.m)
        if gcd != 1: raise ValueError(f"No inverse exists (gcd={gcd})")
        return self.normalize(x)
    def solve_linear(self, a, b):
        gcd, x0, _ = self.extended_gcd(self.normalize(a), self.m)
        if self.normalize(b) % gcd != 0: return []
        x0 = self.normalize(x0 * (self.normalize(b) // gcd))
        step = self.m // gcd
        return sorted([(x0 + k * step) % self.m for k in range(gcd)])
    def phi(self, n):
        result, temp_n = n, n
        p = 2
        while p * p <= temp_n:
            if temp_n % p == 0:
                while temp_n % p == 0: temp_n //= p
                result -= result // p
            p += 1
        if temp_n > 1: result -= result // temp_n
        return result
    def factorize(self, n):
        factors, d, temp_n = [], 2, n
        while d * d <= temp_n:
            while (temp_n % d) == 0:
                factors.append(d)
                temp_n //= d
            d += 1
        if temp_n > 1: factors.append(temp_n)
        return factors

# ===================== WEB INTERFACE =====================
st.set_page_config(page_title="Discrete Math Web Suite", layout="wide")
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["Modular Calculator", "Set Theory", "Logic Functions"])

# --- MODULAR CALCULATOR & SET THEORY (SAME AS BEFORE) ---
if page == "Modular Calculator":
    st.title("🔢 Modular Arithmetic & Number Theory")
    m_val = st.number_input("Step 1: Set Modulus (m / n)", min_value=1, value=10, step=1)
    calc = ModularCalculator(m_val)
    st.divider()
    col_a, col_b = st.columns(2)
    with col_a: a = st.number_input("Enter Value 'a'", value=0, step=1)
    with col_b: b = st.number_input("Enter Value 'b'", value=0, step=1)
    st.write("### Operations")
    r1_c1, r1_c2, r1_c3 = st.columns(3)
    r2_c1, r2_c2, r2_c3 = st.columns(3)
    r3_c1, r3_c2, r3_c3 = st.columns(3)
    if r1_c1.button("Add (a+b)", use_container_width=True): st.success(f"Result: {calc.add(a, b)}")
    if r1_c2.button("Subtract (a-b)", use_container_width=True): st.success(f"Result: {calc.subtract(a, b)}")
    if r1_c3.button("Multiply (a*b)", use_container_width=True): st.success(f"Result: {calc.multiply(a, b)}")
    if r2_c1.button("Exponentiation (a^b)", use_container_width=True): st.success(f"Result: {calc.power(a, b)}")
    if r2_c2.button("Modular Inverse (a⁻¹)", use_container_width=True):
        try: st.success(f"Result: {calc.inverse(a)}")
        except Exception as e: st.error(e)
    if r2_c3.button("Solve ax ≡ b", use_container_width=True):
        sols = calc.solve_linear(a, b)
        st.success(f"x ∈ {{{', '.join(map(str, sols))}}}" if sols else "No solution exists")
    st.write("---")
    st.write("### Number Theory")
    if r3_c1.button("Euler's Phi φ(n)", use_container_width=True): st.info(f"φ({m_val}) = {calc.phi(m_val)}")
    if r3_c2.button("Factorize n", use_container_width=True): st.info(f"Factors: {calc.factorize(m_val)}")
    if r3_c3.button("GCD & LCM(a,b)", use_container_width=True):
        g = math.gcd(a, b); l = abs(a * b) // g if g != 0 else 0
        st.info(f"GCD: {g} | LCM: {l}")

elif page == "Set Theory":
    st.title("🔘 Set Theory Operations")
    set_a_raw = st.text_input("Set A (comma separated)", "1, 2, 3")
    set_b_raw = st.text_input("Set B (comma separated)", "3, 4, 5")
    A = set(x.strip() for x in set_a_raw.split(",") if x.strip())
    B = set(x.strip() for x in set_b_raw.split(",") if x.strip())
    st.write(f"**A** = `{A if A else '∅'}` | **B** = `{B if B else '∅'}`")
    c1, c2, c3, c4, c5 = st.columns(5)
    if c1.button("Union (A∪B)", use_container_width=True): st.code(f"A ∪ B = {A | B}")
    if c2.button("Intersection (A∩B)", use_container_width=True): st.code(f"A ∩ B = {A & B}")
    if c3.button("Difference (A-B)", use_container_width=True): st.code(f"A - B = {A - B}")
    if c4.button("Symm. Diff (AΔB)", use_container_width=True): st.code(f"A Δ B = {A ^ B}")
    if c5.button("Power Set (A)", use_container_width=True):
        s = list(A); ps = [set(x) for x in itertools.chain.from_iterable(itertools.combinations(s, r) for r in range(len(s)+1))]
        st.code(ps)

# --- LOGIC FUNCTIONS (WITH STEP-BY-STEP) ---
else:
    st.title("✔️ Logic & Truth Tables")
    

    with st.expander("Keyboard Guide"):
        st.write("`->` : Implication | `<->` : Biconditional | `and`, `or`, `not`, `^` (XOR)")
        st.info("Tip: Use parentheses like `(p and q) -> (p or r)` to see steps!")

    expr_raw = st.text_input("Enter Logical Expression", "(p and q) -> (p or r)")
    
    if st.button("Generate Step-by-Step Table"):
        # 1. Identify Variables (p, q, r...)
        vars = sorted(list(set(re.findall(r'\b[a-z]\b', expr_raw.lower()))))
        
        # 2. Extract Sub-expressions inside parentheses
        # Matches patterns inside ( )
        subs = re.findall(r'\((.*?)\)', expr_raw.lower())
        
        # 3. Preparation for Evaluation
        def clean_logic(text):
            return text.lower().replace('<->', '==').replace('->', '<=').replace('↔', '==').replace('→', '<=')

        full_expr_clean = clean_logic(expr_raw)
        
        if not vars:
            st.warning("Please use variables like p, q, r.")
        else:
            table_rows = []
            # Create every combination of T/F
            for vals in itertools.product([True, False], repeat=len(vars)):
                ctx = dict(zip(vars, vals))
                
                # Base variables
                row = {v.upper(): ("T" if ctx[v] else "F") for v in vars}
                
                # Evaluate Sub-expressions (Steps)
                for sub in subs:
                    try:
                        sub_res = eval(clean_logic(sub), {"__builtins__": None}, ctx)
                        row[f"({sub.upper()})"] = "T" if sub_res else "F"
                    except:
                        row[f"({sub.upper()})"] = "Error"
                
                # Evaluate Full Result
                try:
                    final_res = eval(full_expr_clean, {"__builtins__": None}, ctx)
                    row["FINAL RESULT"] = "T" if final_res else "F"
                except:
                    row["FINAL RESULT"] = "Error"
                
                table_rows.append(row)
            
            # Use Pandas for a beautiful table
            df = pd.DataFrame(table_rows)
            st.subheader("Step-by-Step Analysis")
            st.table(df)
import random

# Фіксуємо зерно генератора, щоб цифри при запуску 1 в 1 збігалися зі звітом
random.seed(13)

def block1():
    print("=== БЛОК 1: Умовна ймовірність та перевірка незалежності ===")
    N_list = [100, 1000, 10000, 100000, 1000000]
    p_B = 0.30
    p_A_given_B = 0.70
    p_A_given_notB = 0.10
    p_B_given_A_exact = 0.75

    for N in N_list:
        m_A = m_B = m_AB = 0
        for _ in range(N):
            is_B = random.random() < p_B
            is_A = random.random() < (p_A_given_B if is_B else p_A_given_notB)
            if is_A: m_A += 1
            if is_B: m_B += 1
            if is_A and is_B: m_AB += 1
        w_A = m_A / N
        w_B = m_B / N
        w_AB = m_AB / N
        w_A_given_B = m_AB / m_B if m_B else 0
        w_B_given_A = m_AB / m_A if m_A else 0
        err = abs(w_B_given_A - p_B_given_A_exact)
        print(f"N={N:<7} | W(A)={w_A:.4f} | W(B)={w_B:.4f} | W(A∩B)={w_AB:.4f} | W(A|B)={w_A_given_B:.4f} | W(B|A)={w_B_given_A:.4f} | Похибка={err:.4f}")

def block2():
    print("\n=== БЛОК 2 (Варіант 2: Двофакторна автентифікація 2FA) ===")
    N2 = 100000
    m_A = m_B = m_AB = m_AuB = m_fail = 0
    for _ in range(N2):
        is_A = random.random() < 0.85
        is_B = (random.random() < 0.90) if is_A else False
        if is_A: m_A += 1
        if is_B: m_B += 1
        if is_A and is_B: m_AB += 1
        if is_A or is_B: m_AuB += 1
        if not (is_A and is_B): m_fail += 1

    w_A = m_A / N2
    w_B = m_B / N2
    w_AB = m_AB / N2
    w_AuB = m_AuB / N2
    w_A_given_B = m_AB / m_B
    w_B_given_A = m_AB / m_A
    w_fail = m_fail / N2

    print(f"P(A)          : Стат={w_A:.4f}, Точна=0.8500, Похибка={abs(w_A-0.85):.4f}")
    print(f"P(B)          : Стат={w_B:.4f}, Точна=0.7650, Похибка={abs(w_B-0.765):.4f}")
    print(f"P(A∩B)        : Стат={w_AB:.4f}, Точна=0.7650, Похибка={abs(w_AB-0.765):.4f}")
    print(f"P(A∪B)        : Стат={w_AuB:.4f}, Точна=0.8500, Похибка={abs(w_AuB-0.85):.4f}")
    print(f"P(B|A)        : Стат={w_B_given_A:.4f}, Точна=0.9000, Похибка={abs(w_B_given_A-0.90):.4f}")
    print(f"P(A|B)        : Стат={w_A_given_B:.4f}, Точна=1.0000, Похибка={abs(w_A_given_B-1.0):.4f}")
    print(f"P(notA U notB): Стат={w_fail:.4f}, Точна=0.2350, Похибка={abs(w_fail-0.235):.4f}")

def block3():
    print("\n=== БЛОК 3: Надійність серійно-паралельної системи ===")
    N_list = [100, 1000, 10000, 100000, 1000000]
    p_sys_exact = 0.98 * (1 - 0.10*0.10) * (1 - 0.05*0.05)
    for N in N_list:
        ok = 0
        for _ in range(N):
            lb = random.random() < 0.98
            web1 = random.random() < 0.90
            web2 = random.random() < 0.90
            db1 = random.random() < 0.95
            db2 = random.random() < 0.95
            if lb and (web1 or web2) and (db1 or db2):
                ok += 1
        w_sys = ok / N
        err = abs(w_sys - p_sys_exact)
        print(f"N={N:<7} | W_sys={w_sys:.4f} | Похибка={err:.4f}")

def block4():
    print("\n=== БЛОК 4 (Варіант 5: Обробка виключень Try-Catch) ===")
    N4 = 100000
    m_A = m_B = m_AB = m_AuB = 0
    for _ in range(N4):
        r = random.random()
        if r < 0.03:
            is_A, is_B = True, True
        elif r < 0.15:
            is_A, is_B = True, False
        elif r < 0.22:
            is_A, is_B = False, True
        else:
            is_A, is_B = False, False
        if is_A: m_A += 1
        if is_B: m_B += 1
        if is_A and is_B: m_AB += 1
        if is_A or is_B: m_AuB += 1

    w_AuB = m_AuB / N4
    abs_err = abs(w_AuB - 0.22)
    rel_err = abs_err / 0.22 * 100
    print(f"P(A)   : Стат={m_A/N4:.4f} (Точна=0.1500)")
    print(f"P(B)   : Стат={m_B/N4:.4f} (Точна=0.1000)")
    print(f"P(A∩B) : Стат={m_AB/N4:.4f} (Точна=0.0300)")
    print(f"P(A∪B) : Стат={w_AuB:.5f} (Точна=0.22000) | Абс. похибка={abs_err:.5f} | Відн. похибка={rel_err:.4f}%")

if __name__ == "__main__":
    block1()
    block2()
    block3()
    block4()

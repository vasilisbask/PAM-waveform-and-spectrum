import numpy as np
import matplotlib.pyplot as plt

# Συνάρτηση για τη δημιουργία Gray Code
# Αυτή τη συνάρτηση την πήρα από τη δικιά σας βιβλιοθήκη commlib
def gray_code(m):
    if m==1:
        g = ['0','1']
    elif m>1:
        gs = gray_code(m-1)
        gsr = gs[::-1]
        gs0 = ['0' + x for x in gs]
        gs1 = ['1' + x for x in gsr]
        g= gs0 + gs1
    return g  

# Συνάρτηση για τη δημιουργία τυχαίας ακολουθίας bits μεγέθους 24 bits
# Αυτή τη συνάρτηση την πήρα από τη δικιά σας βιβλιοθήκη commlib
def random_bits(Nbits):
    return np.random.randint(0, high=2, size=Nbits, dtype=int)

# Συνάρτηση για τη μετατροπή bits σε σύμβολα με χρήση του Gray Code
def bits_to_symbols(bits, gray_codes):
    m = int(np.log2(len(gray_codes))) # Υπολογισμός του πλήθους bits ανά σύμβολο
    n = len(bits) // m # Υπολογισμός του αριθμού των συμβόλων
    symbols = [] # Λίστα για τα σύμβολα
    for i in range(n):
        bit_segment = ''.join(str(bit) for bit in bits[i*m:(i+1)*m])  # Απόσπαση ομάδας bits μήκους m
        gray_index = gray_codes.index(bit_segment)
        symbols.append(gray_index) # Προσθήκη του συμβόλου στη λίστα
    return symbols

# Συνάρτηση για τη δημιουργία τριγωνικού παλμού
def triangular_pulse(t, Ts):
    return np.where(np.abs(t) <= Ts / 2, 1 - 2 * np.abs(t) / Ts, 0)

# Συνάρτηση για τη δημιουργία PAM κυματομορφής
def generate_pam_waveform(symbols, Ts, N, beta, M):
    t = np.linspace(0, len(symbols) * Ts, len(symbols) * N) # Δημιουργία άξονα χρόνου
    x_t = np.zeros_like(t) # Αρχικοποίηση του σήματος x(t)
    for i, symbol in enumerate(symbols):
        amplitude = beta * (2 * symbol - M + 1) # Υπολογισμός πλάτους
        start_index = i * N # Υπολογισμός αρχικού δείκτη για το σύμβολο
        t_pulse = np.linspace(-Ts / 2, Ts / 2, N) # Χρονικός άξονας για τον παλμό
        x_t[start_index:start_index + N] = amplitude * triangular_pulse(t_pulse, Ts) # Ενημέρωση του x_t για τον τριγωνικό παλμό του συμβόλου
    return t, x_t

# Παράμετροι
p = 9  # Τιμή του p σύμφωνα με το τελευταίο ψηφίο του ΑΜ μου:2022069
M = 2**(p-2)  # Υπολογισμός του αριθμού των συμβόλων M με βάση του p
beta = 1  # β=1 όπως αναφέρεται στην εκφώνηση

# Εισαγωγή και έλεγχος τιμών N και Ts
while True:
    try:
        N = int(input("Δώστε τον αριθμό δειγμάτων ανά περίοδο (N >= 1): "))
        if N < 1: # Αν η είσοδος του χρήστη είναι μικρότερη του 1
            raise ValueError("Ο αριθμός των δειγμάτων πρέπει να είναι τουλάχιστον 1.")
        break
    except ValueError as e:
        print(f"Σφάλμα: {e}")

while True:
    try:
        Ts = float(input("Δώστε τη χρονική διάρκεια συμβόλου (Ts > 0) σε δευτερόλεπτα: "))
        if Ts <= 0: # Αν η είσοδος του χρήστη είναι αρνητικός αριθμός
            raise ValueError("Η χρονική διάρκεια πρέπει να είναι θετική.")
        break
    except ValueError as e:
        print(f"Σφάλμα: {e}")

# Δημιουργία τυχαίας ακολουθίας bits
input_bits = random_bits(24) # Κάλεσμα της μεθόδου με παράμετρο το 24 για μέγεθος της ακολουθίας

# Δημιουργία Gray Code και μετατροπή bits σε σύμβολα
gray_codes = gray_code(int(np.log2(M))) # Δημιουργία Gray Code για το M
symbols = bits_to_symbols(input_bits, gray_codes) # Μετατροπή των bits σε σύμβολα

# Δημιουργία της κυματομορφής PAM
t, x_t = generate_pam_waveform(symbols, Ts, N, beta, M)

# Σχεδίαση της κυματομορφής
plt.figure(figsize=(12, 6))
plt.plot(t, x_t, drawstyle='steps-post')  # Σχεδίαση της κυματομορφής
plt.title('Κυματομορφή PAM')  # Τίτλος γραφήματος
plt.xlabel('Χρόνος (s)')  # Ετικέτα άξονα x
plt.ylabel('Πλάτος (Α)')  # Ετικέτα άξονα y
plt.grid()  # Εμφάνιση πλέγματος
plt.show()  # Εμφάνιση γραφήματος
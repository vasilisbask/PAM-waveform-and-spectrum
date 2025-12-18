import numpy as np
import matplotlib.pyplot as plt

# Συνάρτηση για τη δημιουργία τριγωνικού παλμού
def triangular_pulse(t, Ts):
    return np.where(np.abs(t) <= Ts / 2, 1 - 2 * np.abs(t) / Ts, 0)

# Συνάρτηση για τον υπολογισμό φασματικής πυκνότητας ισχύος
def compute_psd(p_t, Ts, N):
    P_f_numeric = np.fft.fftshift(np.fft.fft(p_t, n=N)) * Ts / N # Αριθμητικός υπολογισμός P(f)
    frequencies = np.fft.fftshift(np.fft.fftfreq(N, d=Ts / N))  # Υπολογισμός άξονα συχνοτήτων

    #Αναλυτικός υπολογισμός |P(f)|
    def P_f(f):
        return np.abs(Ts * np.sinc(f * Ts)) # Αναλυτικό φάσμα P(f)

    # Υπολογισμός φασματικής πυκνότητας ισχύος (Sx(f))
    Sx_f_numeric = np.abs(P_f_numeric) ** 2  # Αριθμητικό Sx(f)
    Sx_f_analytic = (P_f(frequencies)) ** 2  # Αναλυτικό Sx(f)

    return frequencies, P_f_numeric, Sx_f_analytic, Sx_f_numeric

# Εισαγωγή και έλεγχος τιμών N και Ts
while True:
    try:
        N = int(input("Δώστε τον αριθμό δειγμάτων ανά περίοδο (N >= 1): "))
        if N < 1:
            raise ValueError("Ο αριθμός των δειγμάτων πρέπει να είναι τουλάχιστον 1.")
        break
    except ValueError as e:
        print(f"Σφάλμα: {e}")

while True:
    try:
        Ts = float(input("Δώστε τη χρονική διάρκεια συμβόλου (Ts > 0) σε δευτερόλεπτα: "))
        if Ts <= 0:
            raise ValueError("Η χρονική διάρκεια πρέπει να είναι θετική.")
        break
    except ValueError as e:
        print(f"Σφάλμα: {e}")

# Δημιουργία τριγωνικού παλμού p(t)
t_pulse = np.linspace(-Ts / 2, Ts / 2, N) # Χρονικός άξονας για τον παλμό
p_t = triangular_pulse(t_pulse, Ts) # Δημιουργία του τριγωνικού παλμού p(t)

# Υπολογισμός φάσματος P(f) και φασματικής πυκνότητας ισχύος Sx(f)
frequencies, P_f_numeric, Sx_f_analytic, Sx_f_numeric = compute_psd(p_t, Ts, N)

# Διάγραμμα για τη Σύγκριση Αναλυτικού και Αριθμητικού P(f)
plt.figure(figsize=(10, 8))
plt.subplot(2, 1, 1)
plt.plot(frequencies, np.abs(P_f_numeric), label="Αριθμητικό P(f)", linestyle='-', color='blue') # Αριθμητικό P(f)
plt.plot(frequencies, Ts * np.sinc(frequencies * Ts), label="Αναλυτικό P(f)", linestyle='--', color='orange') # Αναλυτικό P(f)
plt.title("Ανάλυση Φάσματος P(f)") # Τίτλος γραφήματος
plt.xlabel("Συχνότητα (Hz)") # Ετικέτα άξονα x
plt.ylabel("|P(f)|") # Ετικέτα άξονα y
plt.legend(loc="upper right")
plt.grid(True, linestyle='--')

# Διάγραμμα για τη Φασματική Πυκνότητα Ισχύος (Sx(f))
plt.subplot(2, 1, 2)
plt.plot(frequencies, Sx_f_numeric, label="Αριθμητικό Sx(f)", linestyle='-', color='green') # Αριθμητικό P(f)
plt.plot(frequencies, Sx_f_analytic, label="Αναλυτικό Sx(f)", linestyle='--', color='red') # Αναλυτικό P(f)
plt.title("Φασματική Πυκνότητα Ισχύος Sx(f)") # Τίτλος γραφήματος
plt.xlabel("Συχνότητα (Hz)") # Ετικέτα άξονα x
plt.ylabel("Sx(f)") # Ετικέτα άξονα y
plt.legend(loc="upper right")
plt.grid(True, linestyle='--')

# Προσαρμογή γραφήματος
plt.tight_layout()
plt.show() # Εμφάνιση γραφημάτων
from machine import Pin, PWM
import time

# --- Configuração de Hardware BitDogLab (HDB) ---
LED_PIN = 13

# 1. Cria um objeto Pin para o LED
led_vermelho_pin = Pin(LED_PIN)

# 2. Cria o objeto PWM no pino
pwm_vermelho = PWM(led_vermelho_pin)

# --- Constantes do PWM ---
# A resolução do PWM no Raspberry Pi Pico é 16 bits, então o máximo é 65535
MAX_DUTY = 65535 

# --- Funções de Teste ---

def set_duty_percent(percent):
    """Calcula e define o Duty Cycle com base em uma porcentagem (0-100%)."""
    duty_value = int(MAX_DUTY * (percent / 100))
    pwm_vermelho.duty_u16(duty_value)
    print(f"Duty: {percent}% ({duty_value} / {MAX_DUTY})")

def set_frequency(freq):
    """Define a frequência do PWM em Hz."""
    pwm_vermelho.freq(freq)
    print(f"Frequência definida para {freq} Hz")
    
def main():
    print("--- Início do Teste PWM ---")
    
    # --- Teste 1: Frequência Padrão e Variação do Duty Cycle ---
    
    # Definir uma frequência alta (1kHz) para o primeiro teste de brilho
    set_frequency(1000) 
    
    duty_cycles = [0, 25, 50, 75, 100]
    
    print("\n[Teste 1: Variação do Duty Cycle a 1 kHz]")
    for duty in duty_cycles:
        set_duty_percent(duty)
        time.sleep(2) # Pausa para observar o brilho

    # Desliga o LED após o teste de Duty Cycle
    set_duty_percent(0)
    time.sleep(1)

    # --- Teste 2: Variação da Frequência com Duty Fixo (50%) ---

    # Fixar o Duty Cycle em 50%
    set_duty_percent(50) 
    
    frequencies = [100, 1000, 10000]
    
    print("\n[Teste 2: Variação da Frequência a 50% Duty]")
    for freq in frequencies:
        set_frequency(freq)
        time.sleep(3) # Pausa para observar a cintilação

    # Finaliza o programa desligando o LED
    set_duty_percent(0)
    print("\n--- Fim do Teste PWM ---")
    
if __name__ == "__main__":
    main()
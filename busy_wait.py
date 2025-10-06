# Importa as classes de controle de tempo e GPIO
from machine import Pin
import time

 
LED_AZUL = Pin(12, Pin.OUT) 
LED_VERMELHO = Pin(13, Pin.OUT) 
LED_VERDE = Pin(11, Pin.OUT) 

 
BTN_A = Pin(5, Pin.IN, Pin.PULL_UP) 
BTN_B = Pin(6, Pin.IN, Pin.PULL_UP) 
BTN_C = Pin(10, Pin.IN, Pin.PULL_UP)  

# Variável de estado para controlar qual cor deve piscar
cor_ativa = "VERMELHO" 

# Função auxiliar para desligar todos os LEDs
def desligar_todos_leds():
    LED_AZUL.value(0)
    LED_VERMELHO.value(0)
    LED_VERDE.value(0)

def main():
    global cor_ativa
    desligar_todos_leds()
    
    # Parâmetro de tempo do Busy-Wait (500 ms)
    DELAY_MS = 500
    
    while True:
        # --- 1. Lógica do Busy-Wait (Pisca 500ms ON / 500ms OFF) ---
        
        # Identifica o pino a ser ligado baseado na cor_ativa
        pino_led = None
        if cor_ativa == "VERMELHO":
            pino_led = LED_VERMELHO
        elif cor_ativa == "AZUL":
            pino_led = LED_AZUL
        elif cor_ativa == "VERDE":
            pino_led = LED_VERDE
        
        # AÇÃO 1: Liga o LED
        if pino_led:
            pino_led.value(1)
        
        # BUSY-WAIT (Delay Ativo): CPU bloqueada por 500ms
        time.sleep_ms(DELAY_MS)
        
        # AÇÃO 2: Desliga o LED
        desligar_todos_leds()
        
        # BUSY-WAIT (Delay Ativo): CPU bloqueada por 500ms
        time.sleep_ms(DELAY_MS)
        
        
        # --- 2. Leitura dos Botões (Verificada Apenas após cada Ciclo de 1000ms) ---
        
        # Leitura: Pin.value() == 0 significa que o botão está PRESSIONADO (Pull-up)
        
        if BTN_A.value() == 0:
            cor_ativa = "VERMELHO"
            print("Botão A pressionado: Ativando Vermelho")
        
        if BTN_B.value() == 0:
            cor_ativa = "AZUL"
            print("Botão B pressionado: Ativando Azul")
            
        if BTN_C.value() == 0:
            cor_ativa = "VERDE"
            print("Botão C (GPIO 0) pressionado: Ativando Verde")

# Execução do programa
if __name__ == "__main__":
    main()
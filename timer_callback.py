from machine import Pin, Timer
import time

# --- Variáveis Globais de Configuração ---
# O estado dos LEDs e a cor ativa devem ser globais, pois são acessados pela ISR (callback)
LED_AZUL = Pin(12, Pin.OUT)
LED_VERMELHO = Pin(13, Pin.OUT)
LED_VERDE = Pin(11, Pin.OUT)

BTN_A = Pin(5, Pin.IN, Pin.PULL_UP)
BTN_B = Pin(6, Pin.IN, Pin.PULL_UP)
BTN_C = Pin(10, Pin.IN, Pin.PULL_UP)

# Estado global: qual LED deve ser ativo a cada pulso do Timer (controlado pelo loop principal)
COR_PISCANDO = LED_AZUL # Inicia Vermelho

# Estado global: controla se o LED está LIGADO (1) ou DESLIGADO (0)
ESTADO_LED = 0

# Função auxiliar para desligar todos os LEDs
def desligar_todos_leds():
    LED_AZUL.value(0)
    LED_VERMELHO.value(0)
    LED_VERDE.value(0)

# --- Função de Callback do Timer (ISR) ---
# Esta função é executada a cada 500ms pelo hardware do Timer, sem bloquear o loop principal.
def timer_callback(timer):
    global ESTADO_LED, COR_PISCANDO
    
    # 1. Desliga todos os LEDs para garantir que apenas a cor certa pisque
    desligar_todos_leds()
    
    # 2. Alterna o estado (Toggle)
    ESTADO_LED = 1 - ESTADO_LED # Troca 0 por 1, ou 1 por 0
    
    # 3. Aplica o novo estado apenas na cor_ativa
    if ESTADO_LED == 1:
        # Se ESTADO_LED é 1 (LIGADO), COR_PISCANDO é o pino definido pelo loop principal
        COR_PISCANDO.value(1)

# --- Configuração do Timer ---
# Cria um objeto Timer
timer = Timer(-1) # O Timer -1 usa o Timer virtual disponível

# Inicializa o Timer: 
# mode=Timer.PERIODIC (repete) 
# freq=2Hz (2x por segundo = 500ms a cada pulso)
# callback=timer_callback (função a ser chamada)
timer.init(mode=Timer.PERIODIC, freq=2, callback=timer_callback)


# --- Loop Principal (Livre de Bloqueio) ---
def main():
    global COR_PISCANDO
    desligar_todos_leds()
    
    # O loop principal agora só se preocupa em ler os botões e atualizar a cor.
    # Ele é executado o mais rápido possível.
    while True:
        # A leitura dos botões é imediata e não depende do tempo de piscar
        
        # Botão A: Vermelho
        if BTN_A.value() == 0:
            COR_PISCANDO = LED_AZUL
            print("Botão A:  Azul ativado")
            
        # Botão B: Azul
        elif BTN_B.value() == 0:
            COR_PISCANDO = LED_VERDE
            print("Botão B: Verde ativado")
            
        # Botão C: Verde
        elif BTN_C.value() == 0:
            COR_PISCANDO = LED_VERMELHO
            print("Botão C: Vermelho ativado")

        # Pequeno delay para evitar sobrecarregar o processador lendo os pinos
        # (Opcional, mas recomendado para MicroPython)
        time.sleep_ms(10)

if __name__ == "__main__":
    main()
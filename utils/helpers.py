import time

def tomar_captura(driver, nombre_test):
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    nombre_archivo = f"reports/{nombre_test}_{timestamp}.png"
    driver.save_screenshot(nombre_archivo)
    return nombre_archivo

def esperar_elemento(driver, by, selector, timeout=10):
    """Espera explícita para elemento"""
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    return WebDriverWait(driver, timeout).until(EC.presence_of_element_located((by, selector)))
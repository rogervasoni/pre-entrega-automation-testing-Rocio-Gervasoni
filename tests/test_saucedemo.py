from selenium.webdriver.common.by import By
import time 

class TestFlujoCompletoSauceDemo:

    def test_flujo_completo_con_pausas(self, driver):
        driver.get("https://www.saucedemo.com")
        time.sleep(5) 

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        
        assert "/inventory.html" in driver.current_url
        assert "Swag Labs" in driver.title
        time.sleep(5) 

        titulo_seccion = driver.find_element(By.CLASS_NAME, "title").text
        productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
        
        assert titulo_seccion == "Products"
        assert len(productos) > 0 
        
        nombre_producto_a_agregar = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
        print(f"\n✓ Primer producto a agregar: {nombre_producto_a_agregar}")
        time.sleep(5) 

        productos[0].find_element(By.CLASS_NAME, "btn_inventory").click()
        badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        assert badge == "1"
        time.sleep(5) 

        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        
        producto_en_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
        assert producto_en_carrito == nombre_producto_a_agregar
        print(f"✓ Carrito validado. Producto agregado: {producto_en_carrito}")
        
        time.sleep(5) 
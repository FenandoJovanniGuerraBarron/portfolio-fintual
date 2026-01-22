
import math
from typing import Dict, List, Literal, TypedDict, Optional

# ---------------------------------------------------------
# Estructuras de Datos
# ---------------------------------------------------------

class TradeOrder(TypedDict):
    """
    Representa una orden de compra o venta sugerida por el rebalanceo.
    Se utiliza TypedDict para dar estructura clara al resultado.
    """
    ticker: str
    action: Literal["BUY", "SELL"]
    quantity: int

# ---------------------------------------------------------
# Clases del Dominio
# ---------------------------------------------------------

class Stock:
    """
    Clase Stock simple.
    Mantiene el ticker y el precio actual como se solicita en los requisitos.
    """
    def __init__(self, ticker: str, current_price: float):
        self.ticker = ticker.upper()
        self._price = current_price

    def get_current_price(self) -> float:
        """
        Retorna el último precio disponible.
        Requisito explícito: 'A get_current_price() method'.
        """
        return self._price

    def update_price(self, new_price: float) -> None:
        """
        Permite actualizar el precio para simulaciones.
        """
        if new_price < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._price = new_price

    def __repr__(self):
        return f"<Stock {self.ticker}: ${self._price:.2f}>"


class Portfolio:
    """
    Gestiona una colección de acciones (Stock) y sus asignaciones objetivo.
    Provee funcionalidad para rebalancear el portafolio.
    """
    def __init__(self):
        self._stocks: Dict[str, Stock] = {}
        # current holdings: ticker -> cantidad (enteros)
        self._holdings: Dict[str, int] = {}
        # target allocations: ticker -> porcentaje (0.0 a 1.0)
        self._targets: Dict[str, float] = {}

    def add_stock(self, stock: Stock) -> None:
        """Agrega un objeto Stock al universo conocido del portafolio."""
        self._stocks[stock.ticker] = stock
        if stock.ticker not in self._holdings:
            self._holdings[stock.ticker] = 0

    def set_holding(self, ticker: str, quantity: int) -> None:
        """Define la cantidad actual que se posee de una acción."""
        ticker = ticker.upper()
        self._validate_ticker(ticker)
        if quantity < 0:
            raise ValueError("La cantidad de acciones no puede ser negativa.")
        self._holdings[ticker] = quantity

    def set_target_allocation(self, ticker: str, percentage: float) -> None:
        """
        Define el porcentaje del portafolio que esta acción DEBERÍA ocupar.
        """
        ticker = ticker.upper()
        self._validate_ticker(ticker)
        if not (0.0 <= percentage <= 1.0):
            raise ValueError("El porcentaje objetivo debe estar entre 0.0 y 1.0")
        self._targets[ticker] = percentage

    def _validate_ticker(self, ticker: str) -> None:
        if ticker not in self._stocks:
            raise ValueError(f"Stock {ticker} no encontrado en el portafolio. Usar add_stock primero.")

    def _get_total_portfolio_value(self) -> float:
        """
        Calcula el valor total actual del portafolio.
        Suma de (Cantidad * Precio Actual) para todas las acciones.
        """
        total_value = 0.0
        for ticker, qty in self._holdings.items():
            # Usando get_current_price() como se solicitó
            price = self._stocks[ticker].get_current_price()
            total_value += price * qty
        return total_value

    def rebalance(self) -> List[TradeOrder]:
        """
        Calcula las operaciones necesarias para rebalancear el portafolio.
        
        Lógica del Rebalanceo:
        1. Calcular el Valor Total del Portafolio (Equity Total).
        2. Para cada acción, calcular su Equity Objetivo = Equity Total * % Objetivo.
        3. Calcular la diferencia = Equity Objetivo - Equity Actual.
        4. Si diferencia > 0: Necesitamos comprar.
           Si diferencia < 0: Necesitamos vender.
        5. Cantidad de acciones = Diferencia / Precio Actual.
        
        Suposiciones:
        - Solo se pueden operar cantidades enteras de acciones (se redondea).
        - No se consideran costos de transacción ni liquidez.
        """
        
        # Validar que los objetivos sumen 100% (o cerca)
        total_allocation = sum(self._targets.values())
        if not math.isclose(total_allocation, 1.0, rel_tol=1e-5):
            print(f"Nota: Las asignaciones suman {total_allocation:.2f}, no 1.0. El rebalanceo será aproximado.")

        total_value = self._get_total_portfolio_value()
        
        # Si el portafolio vale 0, no hay nada que rebalancear (asumiendo que no hay cash)
        if total_value == 0:
            return []

        orders: List[TradeOrder] = []

        for ticker, stock in self._stocks.items():
            current_qty = self._holdings.get(ticker, 0)
            current_price = stock.get_current_price() # Método solicitado
            target_pct = self._targets.get(ticker, 0.0)
            
            if current_price <= 0:
                continue

            # Cálculos Financieros
            current_equity = current_qty * current_price
            target_equity = total_value * target_pct
            
            diff_equity = target_equity - current_equity
            
            # Cálculo de acciones
            shares_float = diff_equity / current_price
            shares_to_trade = round(shares_float)

            if shares_to_trade == 0:
                continue

            action: Literal["BUY", "SELL"] = "BUY" if shares_to_trade > 0 else "SELL"
            
            orders.append({
                "ticker": ticker,
                "action": action,
                "quantity": abs(shares_to_trade)
            })

        return orders

# ---------------------------------------------------------
# Ejemplo de Uso
# ---------------------------------------------------------
if __name__ == "__main__":
    # 1. Crear Stocks con precios de muestra
    #    (Como junior dev, mantengo esto simple y claro)
    meta = Stock("META", 300.00)
    aapl = Stock("AAPL", 150.00)
    
    # 2. Configurar el Portafolio
    my_portfolio = Portfolio()
    my_portfolio.add_stock(meta)
    my_portfolio.add_stock(aapl)
    
    # 3. Definir Tenencias Actuales
    #    10 META * $300 = $3,000
    #    60 AAPL * $150 = $9,000
    #    Total = $12,000
    my_portfolio.set_holding("META", 10)
    my_portfolio.set_holding("AAPL", 60)
    
    # 4. Definir Asignación Objetivo
    #    40% META -> Objetivo: $4,800
    #    60% AAPL -> Objetivo: $7,200
    my_portfolio.set_target_allocation("META", 0.40)
    my_portfolio.set_target_allocation("AAPL", 0.60)
    
    #Imprimir estado inicial
    print(f"Estado Inicial:")
    print(f"META: {my_portfolio._holdings['META']} acciones")
    print(f"AAPL: {my_portfolio._holdings['AAPL']} acciones")
    print(f"Valor Total: ${my_portfolio._get_total_portfolio_value():,.2f}\n")

    # 5. Ejecutar Rebalanceo
    print("Ejecutando rebalanceo...\n")
    recommendations = my_portfolio.rebalance()
    
    # 6. Mostrar Salida
    #    Esperamos:
    #    META: Tenemos $3,000, queremos $4,800. Faltan $1,800. $1,800 / $300 = +6 acciones (BUY)
    #    AAPL: Tenemos $9,000, queremos $7,200. Sobran $1,800. $1,800 / $150 = -12 acciones (SELL)
    
    print("Recomendaciones:")
    for rec in recommendations:
        print(rec)
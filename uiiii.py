class ContaBancaria:
    def __init__(self, numero_conta, saldo=0, numero_transacoes=0):
        self.__numero_conta = numero_conta 
        self.__saldo = saldo                
        self.__numero_transacoes = numero_transacoes 
    def get_numero_conta(self):
        return self.__numero_conta

    def get_saldo(self):
        return self.__saldo

    def get_numero_transacoes(self):
        return self.__numero_transacoes

    def set_saldo(self, saldo):
        if saldo >= 0:
            self.__saldo = saldo
        else:
            print("Saldo não pode ser negativo.")

    def set_numero_transacoes(self, numero_transacoes):
        if numero_transacoes >= 0:
            self.__numero_transacoes = numero_transacoes
        else:
            print("Número de transações não pode ser negativo.")
    
    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            self.__numero_transacoes += 1  
        else:
            print("Valor de depósito deve ser positivo.")
    
        def sacar(self, valor):
        if valor <= self.__saldo:
            self.__saldo -= valor
            self.__numero_transacoes += 1  
        else:
            print("Saldo insuficiente.")
    
    def exibir_informacoes(self):
        print(f"Conta: {self.__numero_conta}")
        print(f"Saldo: R${self.__saldo:.2f}")
        print(f"Número de transações: {self.__numero_transacoes}")


class ContaUniversitaria(ContaBancaria):
    def __init__(self, numero_conta, saldo=0):
        super().__init__(numero_conta, saldo)  
    
    def depositar(self, valor):
        if valor > 0:
            self.set_saldo(self.get_saldo() + valor)  
        else:
            print("Valor de depósito deve ser positivo.")
    
    def sacar(self, valor):
        if valor <= self.get_saldo():
            self.set_saldo(self.get_saldo() - valor)  
        else:
            print("Saldo insuficiente.")


conta_comum = ContaBancaria(12345, 1000)
conta_comum.depositar(500)
conta_comum.sacar(200)
conta_comum.exibir_informacoes()

conta_universitaria = ContaUniversitaria(67890, 1000)
conta_universitaria.depositar(300)
conta_universitaria.sacar(100)
conta_universitaria.exibir_informacoes()

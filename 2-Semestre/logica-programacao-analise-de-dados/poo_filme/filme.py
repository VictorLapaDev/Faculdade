class Filme:
    def __init__(self, titulo, diretor, genero, ano, duracao, ):
         #=========================================================================================#
        # Atribuindo valor as variaveis
        self._titulo = self._validar_string(titulo, 'titulo')
        self._diretor = self._validar_string(diretor, 'diretor')
        self._genero = self._validar_lista_string(genero, 'genero')
        self._ano = self._validar_int(ano, 'ano')
        self._duracao = self._validar_int(duracao, 'duracao')
        
        #=========================================================
        # Atributos de controle
        
    #=========================================================================================#
    # Validação  
    @staticmethod
    def _validar_string(valor, atributo):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"O atributo {atributo} deve ser um texto não vazio!")
        return valor.strip()
    
    
    
    @staticmethod   
    def _validar_int(valor, atributo):
        if type(valor) is not int or valor <= 0:
            raise ValueError(f"O atributo {atributo} deve ser um número inteiro positivo.")
        return valor
    
    
    
    def _validar_lista_string(self, lista, atributo):
        if not isinstance(lista, list): # Se não é lista
            texto_valido = self._validar_string(lista, atributo) # Valida a string e salva
            return [texto_valido] # Quando o texto for válido, retorna em uma lista para poder adicionar valores
        
        if lista == []: # Se for uma lista, mas vazia
            raise ValueError("O filme precisa possuir pelo menos um gênero.")
        
        lista_valida = []
        generos_vistos = []
        for item in lista:
            texto_valido = self._validar_string(item, atributo)
            if texto_valido.lower() not in generos_vistos:
                lista_valida.append(texto_valido)
                generos_vistos.append(texto_valido.lower())
        return lista_valida
    #=========================================================================================#
    # Propriedades de leitura (@property)
    @property
    def titulo(self):
        return self._titulo

    @property
    def diretor(self):
        return self._diretor  

    @property
    def genero(self):
        return self._genero.copy() # Copy para não conseguirem mudar os generos  

    @property
    def ano(self):
        return self._ano  

    @property
    def duracao(self):
        return self._duracao  
    #=========================================================================================#
    # Representação textual do objeto (__str__)
    def __str__(self):
        minutos = self.duracao % 60
        horas = self.duracao // 60
        
        generos = ""
        for item in self._genero: # Cria uma string com os generos
            if generos == "":
                pass
            else: 
                generos += ", "
            generos += item

        return (f"{self._titulo} - Diretor: {self._diretor} - Genêro(s): {generos} - Duração: {horas}h{minutos:02d}min - Ano: {self._ano}")
    #=========================================================================================#
    # Métodos de exibição de atributos  
    def mostrar_titulo(self):
        print(f"Nome do filme: {self._titulo}")
        
    def mostrar_diretor(self):
        print(f"Nome do diretor: {self._diretor}") 
        
    def mostrar_genero(self):
        generos = ""
        for item in self._genero:
            if generos == "":
                pass
            else: 
                generos += ", "
            generos += item
        print(f"Genêro(s): {generos}")
            
    def mostrar_ano(self):
        print(f"Ano de lançamento: {self._ano}")
        
    def mostrar_duracao(self):
        minutos = self.duracao % 60
        horas = self.duracao // 60
        print(f"Duração: {horas}h{minutos:02d}min")
        
    # Método para mostrar todas as informações
    def mostrar_detalhe(self):
        self.mostrar_titulo()
        self.mostrar_diretor()
        self.mostrar_genero()
        self.mostrar_ano()
        self.mostrar_duracao()
    #=========================================================================================#
    # Métodos de Alterações
    
    def alterar_titulo(self, novo_titulo):
        self._titulo = self._validar_string(novo_titulo, "titulo")
        print(f"Titulo atualizado para: {self._titulo}")
    
    def alterar_diretor(self, novo_diretor):
        self._diretor = self._validar_string(novo_diretor, "diretor")
        print(f"Diretor atualizado para: {self._diretor}")
    
    def alterar_ano(self, novo_ano):
        self._ano = self._validar_int(novo_ano, "ano")
        print(f"Ano atualizado para: {self._ano}")
    
    def alterar_duracao(self, novo_duracao):
        self._duracao = self._validar_int(novo_duracao, "duracao")
        print(f"Duracao atualizado para: {self._duracao}")



    def remover_genero(self, *generos):
        if len(generos) == 0:
            raise ValueError("Informe pelo menos um gênero para remover.")
        
        if len(generos) == 1 and isinstance(generos[0], list): # Verifica se foi adicionado uma lista ao invés de usar args
            generos = generos[0] # novos generos agora vira a lista de generos
            if len(generos) == 0:
                raise ValueError("A lista de gêneros não pode estar vazia.")
            
        generos_lower = [genero.lower() for genero in self._genero]
        para_remover = []

        for genero_atual in generos:
            genero_valido = self._validar_string(genero_atual, 'genero')
            if genero_valido.lower() not in generos_lower:
                raise ValueError(f"O gênero '{genero_valido}' não está cadastrado no filme!")
            
            item_original = self._genero[generos_lower.index(genero_valido.lower())]
            if item_original not in para_remover:
                para_remover.append(item_original)

        if len(self._genero) - len(para_remover) < 1:
            raise ValueError("O filme precisa possuir pelo menos um gênero!")

        for genero in para_remover:
            self._genero.remove(genero)
        
        
        
    def adicionar_genero(self, *novos_genero):
        
        if len(novos_genero) == 0:
            raise ValueError("Informe pelo menos um gênero para adicionar.")
        
        if len(novos_genero) == 1 and isinstance(novos_genero[0], list): # Verifica se foi adicionado uma lista ao invés de usar args
            novos_genero = novos_genero[0] # novos generos agora vira a lista de generos
            if len(novos_genero) == 0:
                raise ValueError("A lista de gêneros não pode estar vazia.")

        for genero_atual in novos_genero:
            genero_valido = self._validar_string(genero_atual, 'genero')
            if genero_valido.lower() not in [gen.lower() for gen in self._genero]:
                self._genero.append(genero_valido)
    
    
    def atualizar_genero(self, antigo, novo):
        antigo_limpo = self._validar_string(antigo, 'genero')
        if antigo_limpo not in self._genero: # Se o genero a ser atualizado não esta cadastrado
            raise ValueError(f"O genêro {antigo_limpo} não está cadastrado no filme!")

        genero_valido = self._validar_string(novo, 'genero') 
        
        if genero_valido in self._genero: # Se o novo genero já existe no filme
            raise ValueError(f"O genêro {novo} já esta cadastrado no filme")

        indice = self._genero.index(antigo_limpo)
        self._genero[indice] = genero_valido
from filme import Filme
import csv
class Catalogo:
    def __init__(self):
        #==========================================================
        # Atribuindo valores aos atributos
        
        #=========================================================
        # Atributos de controle
        self.filmes = []
        self.reproducoes = {}
        self.avaliacoes = {}
        self.media_avaliacao = {}
        self.favoritos = []
        self.filme_atual = None
    
    #================================================
    # Validação 
    
    #==================================================================
    # Propriedades de leitura
    
    #========================================================
    # Métodos de exibição
    def listar_filmes(self):
        if not self.filmes:
            print("Nenhum filme cadastrado no catálogo")
        else:
            for i, filme in enumerate(self.filmes, start = 1):
                print(f"{i} - {filme}")
        
    def filtrar_por_titulo(self, termo):
        if termo is None:
            raise ValueError("É necessário procurar por algum termo")
        termo = self._normalizar(str(termo))
        if termo == "":
            raise ValueError("É necessário procurar por algum termo")
        return [filme for filme in self.filmes if termo in self._normalizar(filme.titulo)]
    
    def filtrar_por_diretor(self, termo):
        if termo is None:
            raise ValueError("É necessário procurar por algum termo")
        termo = self._normalizar(str(termo))
        if termo == "":
            raise ValueError("É necessário procurar por algum termo")
        return [filme for filme in self.filmes if termo in self._normalizar(filme.diretor)]
    
    def filtrar_por_ano(self, termo):
        if type(termo) is not int:
            raise ValueError("Insira um valor numérico")
        if termo > 0:
            return [filme for filme in self.filmes if termo == filme.ano]
        raise ValueError("Pesquise por um ano válido")
        
    def filtrar_por_duracao(self, minimo, maximo): # em minutos
        if type(minimo) is not int or type(maximo) is not int:
            raise ValueError("Insira um valor numérico")
        if minimo > 0 and maximo > 0 and minimo <= maximo:
            return [filme for filme in self.filmes if minimo <= filme.duracao <= maximo]
        raise ValueError("Insira um valor válido")
    
    def filtrar_por_genero(self, *generos):
        if len(generos) == 0:
            raise ValueError("Informe pelo menos um gênero para filtrar")
        
        generos_tratados = [] # Agrupa os generos a serem buscados
        for genero in generos:
            if not isinstance(genero, str) or not genero.strip():
                raise ValueError("O gênero deve ser um texto não vazio ")
            generos_tratados.append(self._normalizar(genero))        

        resultados = []
        for filme in self.filmes:
            generos_filme = [self._normalizar(item) for item in filme.genero] # Agrupa os generos de cada filme no for
            # Retorna o genero se ele possuir um dos generos buscados
            if any(genero in generos_filme for genero in generos_tratados):
                resultados.append(filme)

        return resultados
    
    
    def listar_favoritos(self):
        if not self.favoritos:
            print("Não há filmes favoritados")
        else:
            for filme in self.favoritos:
                print(filme)
            
    def listar_avaliacoes(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto do tipo filme.")
        if filme not in self.filmes:
            print("Filme não cadastrado no catálogo!")
            return False
        notas = self.avaliacoes[filme]
        media = self.media_avaliacao[filme]    
        if not notas:
            print(f"{filme.titulo} ainda não possui avaliações")
        else:
            print(f"Filme: {filme.titulo}")
            print(f"Notas registradas({len(notas)}): {notas}")
            print(f"Média de avaliação: {media}")
        return True
    
    
    def listar_filmes_detalhado(self):
        if not self.filmes:
            return print("Nenhum filme cadastrado no catálogo")
            
        for i, filme in enumerate(self.filmes, start = 1):
            media = self.media_avaliacao[filme]
            media = f"{media}/10" if media is not None else "Sem avaliações"
            fav_str = "⭐ Favorito" if filme in self.favoritos else ""
            print(f"{i} - {filme} | Avaliação: {media} | Reproduções: {self.reproducoes[filme]} | {fav_str}")
            
    def mostrar_filme_detalhado(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("Insira um objeto do tipo filme!")
        if filme not in self.filmes:
            print("Filme não cadastrado")
            return False
        
        media = self.media_avaliacao[filme]
        media = f"{media}/10" if media is not None else "Sem avaliações"
        fav_str = "⭐ Favorito" if filme in self.favoritos else ""
        print(f"{filme} | Avaliação: {media} | Reproduções: {self.reproducoes[filme]} | {fav_str}")
        return True
    #==========================================================
    # Métodos 
    @staticmethod
    def _normalizar(termo):
        return termo.strip().lower()
    
    @staticmethod
    def _validar_avaliacao(nota):
        if type(nota) is not int:
            raise ValueError("A nota deve ser um número!")
            
        if nota not in [nota for nota in range(1, 11)]:
            raise ValueError("Insira um valor de 1 a 10!")

        return nota
    
    
    def verificar_duplicidade(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto do tipo filme.")  
        
        for cadastrada in self.filmes:
            if (
                self._normalizar(cadastrada.titulo) == self._normalizar(filme.titulo) and
                self._normalizar(cadastrada.diretor) == self._normalizar(filme.diretor) and
                cadastrada.ano == filme.ano and
                cadastrada.duracao == filme.duracao
            ):
                return True
        return False
    
    
            
    def adicionar_filme(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto do tipo filme.")
        
        if self.verificar_duplicidade(filme):
            print("Impossível adicionar filme, filme já cadastrado")
            return False
        else:
            # Adiciona o filme
            self.filmes.append(filme)
            # Cria o número de reproduções e avaliação
            self.reproducoes[filme] = 0
            self.avaliacoes[filme] = []
            self.media_avaliacao[filme] = None
            # Print de concluido
            print(f"O filme \033[32m{filme.titulo}\033[0m foi adicionado ao catálogo!")
        return True
                    
        
    def remover_filme(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto do tipo filme.")
        # Verifica se existe no catalago
        if filme not in self.filmes:
            print("Filme não cadastrado no catálogo!")
            return False
        # Verifica se é o filme atual
        if self.filme_atual is filme:
            self.filme_atual = None
         # Verifica se esta favoritado   
        if filme in self.favoritos:
            self.favoritos.remove(filme)
         # Remove as reproducoes   
        self.reproducoes.pop(filme, None)
        # Remove avaliacoes
        self.avaliacoes.pop(filme, None)
        # Remove media avaliacoes
        self.media_avaliacao.pop(filme, None)
        # Remove o filme
        self.filmes.remove(filme)
        return True
        
        
        
    def reproduzir(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto do tipo filme.")
        if filme not in self.filmes:
            print("Filme não cadastrado no catálogo!")
            return False   
        
        if self.filme_atual is filme:
            print(f"O filme {filme.titulo} já esta sendo reproduzido!") 
            return False
        
        self.filme_atual = filme
        self.reproducoes[filme] += 1
        print(f"Reproduzindo {filme}")
        return True
            
            
            
    def pausar(self):
        if self.filme_atual is None:
            print(f"Nenhum filme está sendo reproduzido")
            return False
        print(f"Reprodução pausada: {self.filme_atual.titulo}")
        self.filme_atual = None
        return True
    
    
    
    def favoritar(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto do tipo filme.")
        if filme not in self.filmes:
            print("Filme não cadastrado no catálogo!")
            return False
        if filme in self.favoritos:
            print(f"Filme {filme.titulo} já esta favoritado.")
            return False
        self.favoritos.append(filme)
        print(f"Filme {filme.titulo} foi favoritado.")
        return True
        
        
        
    def desfavoritar(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto do tipo filme.")
        if filme not in self.filmes:
            print("Filme não cadastrado no catálogo!")
            return False
        if filme not in self.favoritos:
            print(f"O filme {filme.titulo} não está favoritado.")
            return False
        self.favoritos.remove(filme)
        print(f"Filme {filme.titulo} foi desfavoritado.")
        return True
    
    
    
    def gerar_media_avaliacao(self, filme):
        if not self.avaliacoes[filme]:
            self.media_avaliacao[filme] = None
            return        
        
        total = sum(self.avaliacoes[filme])
        quant_avaliacao = len(self.avaliacoes[filme])
        self.media_avaliacao[filme] = round(total/quant_avaliacao, 2) 
        
        
        
    def avaliar(self, filme, *notas,):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto do tipo filme.")
        if filme not in self.filmes:
            print("Filme não cadastrado no catálogo!")
            return False
        
        if len(notas) == 0:
            raise ValueError(f"Deve ser inserido ao menos um valor para dar uma nota")

        notas_validadas = [] # Para caso uma nota não for valida, nao adiona nenhuma antes de passar todas corretamente
        for nota in notas:
            nota_validada = self._validar_avaliacao(nota)
            notas_validadas.append(nota_validada)
        
        self.avaliacoes[filme].extend(notas_validadas) # Extend soma a lista já existente
        self.gerar_media_avaliacao(filme)
        return True
    
       #============================================================
   
   # Exportar

    def exportar_csv(self, caminho):
       with open(caminho, "w", encoding="utf-8", newline= "") as arquivo:
           escrever = csv.writer(arquivo)
           cabecalho = ['titulo', 'diretor', 'genero', 'ano', 'duracao', 'avaliacoes', 'media_avaliacoes', 'reproducoes', 'favorita']
           escrever.writerow(cabecalho)
           
           for filme in self.filmes:
               # Salvando variaveis fora da classe filme
                if filme in self.favoritos:
                   favorito = 1
                else:
                    favorito = 0
                reproducoes = self.reproducoes[filme]
                avaliacao_str = ";".join(str(n) for n in self.avaliacoes[filme]) # percorre cada item em avaliacao e transforma em uma só string adicionando ;
                genero_str = ";".join(filme.genero)
                media = self.media_avaliacao[filme]
                
                dados = [
                    filme.titulo,
                    filme.diretor,
                    genero_str,
                    filme.ano,
                    filme.duracao,
                    avaliacao_str,
                    media,
                    reproducoes,
                    favorito
                ]
                escrever.writerow(dados)
                
       print("Catálago exportado com sucesso!")

    def importar_csv(self, caminho):
        with open(caminho, 'r', encoding= 'utf-8', newline= '') as arquivo:
            ler = csv.DictReader(arquivo)
            
            for linha in ler:
                titulo = linha['titulo']
                diretor = linha['diretor']
                genero = linha['genero'].split(";")
                ano = int(linha['ano'])
                duracao = int(linha['duracao'])
                avaliacao = linha.get("avaliacoes", "").strip() # Tira todos os espaços vazios(deixa os ;)
                reproducoes = int(linha.get("reproducoes", 0))
                favorita = int(linha.get("favorita", 0))
                # Não passo a media de avaliacao pq o avaliar gera ela
                
                filme = Filme(titulo, diretor, genero, ano, duracao)
                adicionar = self.adicionar_filme(filme)
                
                if adicionar is not False:
                    if avaliacao:
                        notas = [int(nota) for nota in avaliacao.split(";")] # Remove os % e firma em uma lista de novo como inteiro
                        self.avaliar(filme, *notas)
                    self.reproducoes[filme] = reproducoes
                    if favorita == 1:
                        self.favoritar(filme)
        print("Importação concluida!")
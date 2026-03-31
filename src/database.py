import os
from supabase import create_client
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env que você mostrou no print
load_dotenv()

class Database:
    def __init__(self):
        # Busca os valores reais dentro do seu arquivo .env
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_KEY")
        
        # Verificação para garantir que o .env foi lido com sucesso
        if not url or not key:
            raise Exception("Erro: SUPABASE_URL ou SUPABASE_KEY não encontradas no arquivo .env")
            
        self.supabase = create_client(url, key)

    def cadastrar_com_foto(self, nome, cpf, data_nasc, caminho_foto_local):
        """
        Cadastra um novo usuário garantindo que os nomes das colunas 
        batam com o seu banco: Nome_completo, CPF e Foto.
        """
        try:
            foto_url = "NULL"
            if caminho_foto_local:
                nome_arquivo = f"perfil_{cpf}.jpg"
                with open(caminho_foto_local, "rb") as f:
                    self.supabase.storage.from_("fotos_perfil").upload(
                        path=nome_arquivo, 
                        file=f, 
                        file_options={"upsert": "true"}
                    )
                foto_url = self.supabase.storage.from_("fotos_perfil").get_public_url(nome_arquivo)

            dados = {
                "Nome_completo": nome,
                "CPF": cpf,
                "Data_nascimento": data_nasc,
                "Foto": foto_url
            }
            self.supabase.table("Pessoa").insert(dados).execute()
            return True, "Cadastrado com sucesso!"
        except Exception as e:
            return False, str(e)

    def listar_usuarios(self):
        """
        Retorna todos os registros da tabela Pessoa.
        """
        try:
            res = self.supabase.table("Pessoa").select("*").execute()
            return res.data
        except:
            return []

    def atualizar_usuario(self, cpf_original, dados_novos):
        """
        Atualiza os dados de um usuário existente usando o CPF como referência.
        """
        try:
            self.supabase.table("Pessoa").update(dados_novos).eq("CPF", cpf_original).execute()
            return True, "Dados atualizados com sucesso!"
        except Exception as e:
            return False, str(e)

    def deletar_usuario(self, cpf):
        """
        Remove o usuário permanentemente do banco de dados.
        """
        try:
            self.supabase.table("Pessoa").delete().eq("CPF", cpf).execute()
            return True, "Usuário removido com sucesso!"
        except Exception as e:
            return False, str(e)
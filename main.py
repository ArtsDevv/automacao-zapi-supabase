import argparse
import time
from database import buscar_contatos_pendentes, marcar_mensagem_como_enviada
from ia import gerar_mensagem
from whatsapp import enviar_mensagem

def main(previa=False):
    if previa:
        print("Modo prévia: as mensagens serão só exibidas, nada será enviado nem gravado.\n")
    else:
        print("Iniciando automação de envios...\n")

    contatos = buscar_contatos_pendentes()

    if not contatos:
        print("Nenhum contato pendente para envio encontrado no Supabase.")
        return

    print(f"Encontrados {len(contatos)} contato(s) na fila.\n")

    for contato in contatos:
        id_contato = contato['id']
        nome = contato['nome_contato']
        telefone = contato['telefone']
        contexto = contato.get('contexto')

        mensagem = gerar_mensagem(nome, contexto)

        if previa:
            print(f"💬 {nome}: {mensagem}\n")
            continue

        sucesso = enviar_mensagem(telefone, mensagem, nome)

        if sucesso:
            marcar_mensagem_como_enviada(id_contato, mensagem)
            print(f"🔄 Banco de dados atualizado para o contato ID: {id_contato}\n")

        time.sleep(2)

    print("🏁 Fluxo finalizado com sucesso!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Disparo de mensagens de WhatsApp personalizadas com IA.")
    parser.add_argument("--previa", action="store_true", help="Gera e mostra as mensagens sem enviar nem gravar no banco.")
    args = parser.parse_args()
    main(previa=args.previa)

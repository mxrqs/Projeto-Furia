"""
=====================================================
🤖 BOT OFICIAL DA FURIA GG
=====================================================
Desenvolvido em Python com pyTelegramBotAPI
Autor: Marcus Barros (🔥)
Última revisão: Outubro/2025
=====================================================
"""

# =====================================================
# 📦 IMPORTAÇÕES E CONFIGURAÇÕES INICIAIS
# =====================================================
import os
import logging
from dotenv import load_dotenv
import telebot
from telebot import types

# 🔧 Carrega variáveis de ambiente
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN não encontrado no .env!")

# 🤖 Inicializa o bot
bot = telebot.TeleBot(BOT_TOKEN)

# 🧾 Configura o logger
logging.basicConfig(
    format="%(asctime)s | [%(levelname)s] %(message)s",
    level=logging.INFO,
    datefmt="%H:%M:%S",
)

# =====================================================
# 🔘 MENUS E BOTÕES
# =====================================================
def teclado_estatico():
    """
    Cria um teclado fixo com botões /start e /menu.
    """
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🟢 /start", "📜 /menu")
    return markup


def menu_principal():
    """
    Cria o menu principal com botões inline.
    """
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🎮 Jogos", callback_data="Jogos"),
        types.InlineKeyboardButton("👕 Loja", callback_data="Loja"),
        types.InlineKeyboardButton("📱 Redes Sociais", callback_data="Redes Sociais"),
        types.InlineKeyboardButton("📺 Transmissões", callback_data="Transmissoes"),
        types.InlineKeyboardButton("🏆 Campeonatos", callback_data="Campeonatos"),
        types.InlineKeyboardButton("👊 Elenco", callback_data="Elenco"),
        types.InlineKeyboardButton("❓ Curiosidades", callback_data="Curiosidades"),
    )
    return markup


def submenu_jogos():
    """
    Submenu com opções de jogos.
    """
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🏁 Últimos Jogos", callback_data="UltimosJogos"),
        types.InlineKeyboardButton("⏳ Próximos Jogos", callback_data="ProximosJogos"),
        types.InlineKeyboardButton("🔙 Voltar", callback_data="VoltarMenu"),
    )
    return markup


def voltar_menu():
    """
    Botão para voltar ao menu principal.
    """
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🏠 Voltar ao Menu", callback_data="VoltarMenu"))
    return markup


# =====================================================
# 🧠 FUNÇÕES DE APOIO
# =====================================================
def obter_jogos_filtrados(tipo: str):
    """
    Retorna dados simulados de jogos.
    (Pode ser integrado com uma API no futuro.)
    """
    if tipo == "finished":
        return [
            {"date": "25/10/2025", "team1": "FURIA", "team2": "MOUZ", "event": "IEM Dallas"},
            {"date": "20/10/2025", "team1": "FURIA", "team2": "G2 Esports", "event": "ESL Pro League"},
        ]
    elif tipo == "upcoming":
        return [
            {"date": "02/11/2025", "team1": "FURIA", "team2": "NAVI", "event": "BLAST Premier"},
            {"date": "10/11/2025", "team1": "FURIA", "team2": "Vitality", "event": "PGL Major"},
        ]
    return None


# =====================================================
# 🚀 COMANDOS PRINCIPAIS
# =====================================================
@bot.message_handler(commands=["start", "menu"])
def boas_vindas(message):
    """
    Exibe mensagem inicial e o menu principal.
    """
    nome = message.from_user.first_name or "Fã da FURIA"
    texto = (
        f"🔥 *Bem-vindo(a), {nome}!*\n\n"
        "Você está no *BOT OFICIAL da FURIA GG*!\n"
        "Escolha uma das opções abaixo para continuar 👇"
    )

    bot.send_message(
        message.chat.id,
        texto,
        parse_mode="Markdown",
        reply_markup=menu_principal(),
    )

    logging.info(f"Usuário {nome} iniciou o bot.")


@bot.message_handler(func=lambda message: message.text == "📜 /menu")
def abrir_menu_com_botao(message):
    """
    Abre o menu principal quando o usuário clica no botão de menu.
    """
    boas_vindas(message)


# =====================================================
# 🧭 CALLBACKS (BOTÕES INLINE)
# =====================================================
@bot.callback_query_handler(func=lambda call: True)
def tratar_botoes(call):
    """
    Lida com os botões inline do menu.
    """
    data = call.data
    chat_id = call.message.chat.id
    msg_id = call.message.message_id

    logging.info(f"🖱️ Botão pressionado: {data}")

    try:
        if data == "Jogos":
            bot.edit_message_text(
                "🎮 *Escolha uma opção abaixo:*",
                chat_id,
                msg_id,
                parse_mode="Markdown",
                reply_markup=submenu_jogos(),
            )

        elif data in ["UltimosJogos", "ProximosJogos"]:
            tipo = "finished" if data == "UltimosJogos" else "upcoming"
            titulo = "🏁 *Últimos Jogos da FURIA:*" if tipo == "finished" else "⏳ *Próximos Jogos da FURIA:*"
            jogos = obter_jogos_filtrados(tipo)

            texto = titulo + "\n\n"
            for jogo in jogos:
                texto += (
                    f"📅 *Data:* {jogo['date']}\n"
                    f"🔥 *{jogo['team1']}* vs *{jogo['team2']}*\n"
                    f"🏆 *Evento:* {jogo['event']}\n\n"
                )

            bot.edit_message_text(texto, chat_id, msg_id, parse_mode="Markdown", reply_markup=voltar_menu())

        elif data == "Loja":
            bot.edit_message_text(
                "🛒 *Loja oficial:* [furia.gg](https://www.furia.gg)",
                chat_id, msg_id, parse_mode="Markdown", reply_markup=voltar_menu()
            )

        elif data == "Redes Sociais":
            texto = (
                "🌐 *Siga a FURIA nas redes sociais:*\n\n"
                "📸 Instagram: [@furiagg](https://www.instagram.com/furiagg)\n"
                "🐦 Twitter: [@FURIA](https://x.com/FURIA)\n"
                "🎬 TikTok: [@furia](https://www.tiktok.com/@furia)"
            )
            bot.edit_message_text(texto, chat_id, msg_id, parse_mode="Markdown", reply_markup=voltar_menu())

        elif data == "Transmissoes":
            bot.edit_message_text(
                "📺 *Assista às transmissões ao vivo:*\n"
                "[Twitch.tv/furiatv](https://www.twitch.tv/furiatv)",
                chat_id, msg_id, parse_mode="Markdown", reply_markup=voltar_menu()
            )

        elif data == "Campeonatos":
            texto = (
                "🏆 *Campeonatos recentes da FURIA:*\n\n"
                "• StarLadder Budapest Major\n"
                "• BLAST Rivals Fall\n"
                "• IEM Chengdu"
            )
            bot.edit_message_text(texto, chat_id, msg_id, parse_mode="Markdown", reply_markup=voltar_menu())

        elif data == "Elenco":
            texto = (
                "🧢 *Elenco atual da FURIA (CS2 - 2025):*\n\n"
                "• FalleN — IGL & AWP\n"
                "• KSCERATO — Rifler\n"
                "• yuurih — Rifler\n"
                "• YEKINDAR — Entry Fragger\n"
                "• Molodoy — Support"
            )
            bot.edit_message_text(texto, chat_id, msg_id, parse_mode="Markdown", reply_markup=voltar_menu())

        elif data == "Curiosidades":
            curiosidades = [
                "A FURIA foi fundada em 2017 por Jaime Pádua e André Akkari.",
                "O nome representa agressividade e determinação.",
                "A equipe tem sede em Miami, mas suas raízes são brasileiras.",
                "Já chegou à semifinal do PGL Antwerp Major 2022.",
                "Possui uma linha de roupas oficial — *FURIA Wear*.",
                "FalleN entrou para o time em 2023.",
                "A FURIA Academy forma novos talentos no cenário competitivo.",
            ]
            texto = "❓ *Curiosidades sobre a FURIA:*\n\n" + "\n".join([f"• {c}" for c in curiosidades])
            bot.edit_message_text(texto, chat_id, msg_id, parse_mode="Markdown", reply_markup=voltar_menu())

        elif data == "VoltarMenu":
            bot.edit_message_text(
                "🏠 *Menu Principal:*",
                chat_id,
                msg_id,
                parse_mode="Markdown",
                reply_markup=menu_principal(),
            )

    except Exception as e:
        logging.error(f"⚠️ Erro ao processar botão '{data}': {e}")
        bot.send_message(chat_id, "⚠️ Ocorreu um erro ao processar sua solicitação.")


# =====================================================
# 💬 MENSAGENS GENÉRICAS
# =====================================================
@bot.message_handler(func=lambda message: not message.text.startswith("/"), content_types=["text"])
def apresentacao_inicial(message):
    """
    Mensagem genérica quando o usuário envia texto comum.
    """
    texto = (
        "🔥 Olá! Eu sou o *BOT OFICIAL da FURIA GG*.\n\n"
        "Aqui você encontra informações sobre jogos, elenco, campeonatos, curiosidades e muito mais!\n\n"
        "Use 🟢 /start ou 📜 /menu para começar."
    )
    bot.send_message(message.chat.id, texto, parse_mode="Markdown", reply_markup=teclado_estatico())


# =====================================================
# 🏁 EXECUÇÃO PRINCIPAL
# =====================================================
if __name__ == "__main__":
    logging.info("🤖 BOT DA FURIA iniciado com sucesso!")
    try:
        bot.infinity_polling()
    except KeyboardInterrupt:
        logging.info("🛑 Bot encerrado manualmente.")

import flet as ft

def main(page: ft.Page):
    page.title = "📩 Formulário de Contato"
    page.window_width = 400
    page.window_height = 500
    page.vertical_alignment = ft.MainAxisAlignment.START

    # Campos do formulário
    nome = ft.TextField(label="Nome", width=350)
    email = ft.TextField(label="Email", width=350)
    mensagem = ft.TextField(label="Mensagem", width=350, multiline=True, min_lines=3, max_lines=5)

    # Texto de confirmação (inicialmente vazio)
    confirmacao = ft.Text("", color="green", size=16, weight=ft.FontWeight.BOLD)

    # Função chamada ao clicar em "Enviar"
    def enviar_formulario(e):
        if nome.value.strip() and email.value.strip() and mensagem.value.strip():
            confirmacao.value = "✅ Formulário enviado com sucesso!"
            # Aqui você poderia salvar os dados ou enviar para uma API
            nome.value = ""
            email.value = ""
            mensagem.value = ""
        else:
            confirmacao.value = "⚠️ Por favor, preencha todos os campos."
            confirmacao.color = "red"
        page.update()

    # Botão de envio
    botao_enviar = ft.ElevatedButton(text="Enviar", on_click=enviar_formulario)

    # Adicionando tudo na página
    page.add(
        ft.Text("Formulário de Contato", size=22, weight=ft.FontWeight.BOLD),
        nome,
        email,
        mensagem,
        botao_enviar,
        confirmacao
    )

# Executa o app
ft.app(target=main)



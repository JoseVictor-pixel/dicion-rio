#conselho aleatorizados ecológicos
@bot.command()
async def econselho(ctx):
    conselhos= [
    'Você pode dizer ao seu responsável a optar usar bicicletas ao invez de carro, carro geram muita poluição!A bicicleta também pode ser um exercício ',
    'Descarte pilhas em um lugar adequado para evitar a contaminação do solo, isso pode ser grave e prejudicar a sua alimentaçaõ e a fauna e flora local!',
    'Quando escovar os dentes feche a torneira pra não desperdiçar água',
    'No banho enquanto estiver se ensaboando desligue o chuveiro',
    'Separe corretamente o lixo reciclável',
    'deixe o lixo orgânico em um lugar adequado',
    'Descarte aparelho eletrônicos ou domésticos em um lugar adequado',
    'Opte por sacolas ecológicas quando for no supermercado, sacolas plásticas podem ser perigosas pra animais'

]
    resultado = random.choice(conselhos)
    await ctx.send(resultado)

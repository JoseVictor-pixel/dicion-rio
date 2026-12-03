@bot.command()
async def piada(ctx):
    trocadilhos= [
        "O que o pato disse para a pata? Vem quá!",
        "Por que o livro de matemática se suicidou? Porque tinha muitos problemas.",
        "Qual é o rei dos queijos? O reiqueijão.",
        "Qual é o rei dos queijos? O reiqueijão.",
        "O que o cavalo foi fazer no orelhão? Passar um trote.",
        "Por que a vaca foi para o espaço? Para visitar a Via Láctea.",
        "Qual é o peixe que caiu do décimo andar? Aaaaaatum!",
        "O que o chão falou para a mesa? Fecha as pernas que eu tô vendo tudo.",
        "Por que o computador foi ao médico? Porque estava com um vírus.",
        "Qual é o contrário de paixão? Mãeteto.",
        "O que uma impressora disse para outra? Essa folha é sua ou é impressão minha?",
        "Por que o jacaré tirou o filho da escola? Porque ele réptil de ano.",
        "Qual é o animal mais antigo do mundo? A zebra, porque é em preto e branco."
    ]   
    re1sultado= random.choice(trocadilhos)
    await ctx.send(re1sultado)

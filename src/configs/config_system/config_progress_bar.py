def config_progress_bar(bloco_atual, tamanho_do_bloco, tamanho_total):
    """Calcula e exibe a barra de progresso no terminal."""
    if tamanho_total > 0:
        # Calcula os bytes baixados até o momento
        bytes_baixados = bloco_atual * tamanho_do_bloco
        porcentagem = (bytes_baixados / tamanho_total) * 100

        # Garante que a porcentagem não ultrapasse 100% no fim do arquivo
        porcentagem = min(porcentagem, 100.0)

        # Cria uma barra visual de 30 caracteres
        barra_preenchida = int(30 * porcentagem / 100)
        barra = "█" * barra_preenchida + "-" * (30 - barra_preenchida)

        # \r faz o cursor voltar para o início da linha, atualizando o terminal
        print(f"\rDownload: |{barra}| {porcentagem:.1f}%", end="")
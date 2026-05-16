NOTA_MIN = 0.0
NOTA_MAX = 10.0
MEDIA_APROVACAO = 7.0
MEDIA_REPROVACAO = 4.0


def valida_nota(nota):
    """Verifica se a nota está entre 0 e 10."""

    if nota < NOTA_MIN or nota > NOTA_MAX:
        raise ValueError(f"Nota fora do intervalo: {nota}")


def calcula_media(n1, n2, n3):
    """Calcula a media ponderada: a terceira nota vale 2x."""

    for n in (n1, n2, n3):
        valida_nota(n)

    return (n1 + n2 + 2 * n3) / 4


def situacao(media):
    """Retorna 'aprovado', 'recuperacao' ou 'reprovado'."""

    if media >= MEDIA_APROVACAO:
        return "aprovado"

    if media >= MEDIA_REPROVACAO:
        return "recuperacao"

    return "reprovado"
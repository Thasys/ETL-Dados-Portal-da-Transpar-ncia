from django.db import models


class DimTempo(models.Model):
    data_completa = models.DateField(
        unique=True, help_text="Data única do evento")
    ano = models.IntegerField()
    mes = models.IntegerField()
    dia = models.IntegerField()
    trimestre = models.IntegerField()

    def __str__(self):
        return self.data_completa.strftime('%d/%m/%Y')


class DimFavorecido(models.Model):
    cpf_cnpj = models.CharField(max_length=20, unique=True)

    nome = models.CharField(max_length=255, null=True, blank=True)
    uf = models.CharField(max_length=2, null=True, blank=True)

    def __str__(self):

        return self.nome or self.cpf_cnpj


class DimOrgao(models.Model):
    ug = models.CharField(max_length=255, unique=True)
    unidade_orcamentaria = models.CharField(
        max_length=255, null=True, blank=True)
    orgao = models.CharField(max_length=255, null=True, blank=True)
    orgao_superior = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.ug


class DimTipoDespesa(models.Model):

    grupo_despesa = models.CharField(max_length=255, null=True, blank=True)
    elemento_despesa = models.CharField(max_length=255, null=True, blank=True)
    modalidade_despesa = models.CharField(
        max_length=255, null=True, blank=True)

    class Meta:
        unique_together = (
            'grupo_despesa', 'elemento_despesa', 'modalidade_despesa')

    def __str__(self):

        return f"{self.grupo_despesa or 'N/A'} - {self.elemento_despesa or 'N/A'}"


class DimProgramaGoverno(models.Model):

    programa_de_governo = models.CharField(
        max_length=255, null=True, blank=True)

    acao = models.CharField(max_length=255, null=True, blank=True)

    subtitulo_localizador = models.CharField(
        max_length=255, null=True, blank=True)

    class Meta:
        unique_together = ('programa_de_governo', 'acao',
                           'subtitulo_localizador')

    def __str__(self):
        return self.acao or "Ação não informada"


class FatoDespesa(models.Model):
    valor_pago = models.DecimalField(max_digits=15, decimal_places=2)
    tempo = models.ForeignKey(DimTempo, on_delete=models.CASCADE)
    favorecido = models.ForeignKey(DimFavorecido, on_delete=models.CASCADE)
    orgao = models.ForeignKey(DimOrgao, on_delete=models.CASCADE)
    tipo_despesa = models.ForeignKey(DimTipoDespesa, on_delete=models.CASCADE)
    programa_governo = models.ForeignKey(
        DimProgramaGoverno, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.favorecido.nome} - R$ {self.valor_pago}"

from django.core.management.base import BaseCommand
from django.db import transaction
from unidecode import unidecode
import pandas as pd
import numpy as np
from analise_financeira.models import DimTempo, DimFavorecido, DimOrgao, DimTipoDespesa, DimProgramaGoverno, FatoDespesa


def limpar_nome_coluna(nome_coluna):
    if nome_coluna.startswith('ï»¿'):
        nome_coluna = nome_coluna[3:]
    nome_decodificado = unidecode(nome_coluna)
    nome_limpo = nome_decodificado.replace('"', '').strip().lower()
    nome_limpo = nome_limpo.replace(' ', '_').replace('(', '').replace(')', '')
    return nome_limpo


class Command(BaseCommand):
    help = 'Lê o arquivo CSV de despesas, limpa os dados e carrega no banco de dados do Django.'

    def handle(self, *args, **options):
        caminho_arquivo = 'dados/documentos.csv'
        self.stdout.write(self.style.NOTICE(
            f'Iniciando carregamento do arquivo: {caminho_arquivo}'))

        try:
            df_bruto = pd.read_csv(caminho_arquivo, sep=';', encoding='latin1')
            self.stdout.write(self.style.SUCCESS(
                'Arquivo CSV carregado com sucesso.'))
        except FileNotFoundError:
            self.stderr.write(self.style.ERROR(
                f'ERRO: Arquivo não encontrado em "{caminho_arquivo}".'))
            return

        self.stdout.write(self.style.NOTICE(
            'Iniciando limpeza e transformação dos dados...'))

        df_bruto.columns = [limpar_nome_coluna(
            col) for col in df_bruto.columns]

        df_bruto['valor_pago'] = df_bruto['valor'].str.replace(
            '.', '', regex=False).str.replace(',', '.', regex=False)
        df_bruto['valor_pago'] = pd.to_numeric(
            df_bruto['valor_pago'], errors='coerce')

        df_bruto[['cpf_cnpj_favorecido', 'nome_favorecido']
                 ] = df_bruto['favorecido'].str.split(' - ', n=1, expand=True)
        df_bruto['data_pagamento'] = pd.to_datetime(
            df_bruto['data'], format='%d/%m/%Y', errors='coerce')

        df_bruto.replace(['sem_informac', 'sem_informacao',
                         'multiplo'], np.nan, inplace=True)
        df_bruto.dropna(
            subset=['data_pagamento', 'valor_pago', 'cpf_cnpj_favorecido'], inplace=True)

        self.stdout.write(self.style.SUCCESS('Limpeza de dados concluída.'))

        self.stdout.write(self.style.NOTICE(
            'Iniciando carga no banco de dados. Isso pode levar um tempo...'))

        self.stdout.write(self.style.WARNING(
            'Limpando dados antigos para evitar duplicatas...'))
        FatoDespesa.objects.all().delete()
        DimTempo.objects.all().delete()
        DimFavorecido.objects.all().delete()
        DimOrgao.objects.all().delete()
        DimTipoDespesa.objects.all().delete()
        DimProgramaGoverno.objects.all().delete()

        try:
            with transaction.atomic():
                for _, row in df_bruto.iterrows():
                    tempo_obj, _ = DimTempo.objects.get_or_create(
                        data_completa=row['data_pagamento'].date(),
                        defaults={'ano': row['data_pagamento'].year, 'mes': row['data_pagamento'].month,
                                  'dia': row['data_pagamento'].day, 'trimestre': row['data_pagamento'].quarter}
                    )

                    favorecido_obj, _ = DimFavorecido.objects.get_or_create(
                        cpf_cnpj=row['cpf_cnpj_favorecido'],
                        defaults={'nome': row.get(
                            'nome_favorecido', 'N/A'), 'uf': row.get('uf_do_favorecido')}
                    )

                    orgao_obj, _ = DimOrgao.objects.get_or_create(
                        ug=row['ug'],
                        defaults={'unidade_orcamentaria': row.get('unidade_orcamentaria'), 'orgao': row.get(
                            'orgao'), 'orgao_superior': row.get('orgao_superior')}
                    )

                    tipo_despesa_obj, _ = DimTipoDespesa.objects.get_or_create(
                        grupo_despesa=row.get('grupo_de_despesa'),
                        elemento_despesa=row.get('elemento_de_despesa'),
                        modalidade_despesa=row.get('modalidade_de_despesa')
                    )

                    programa_governo_obj, _ = DimProgramaGoverno.objects.get_or_create(
                        programa_de_governo=row.get('programa_de_governo'),
                        acao=row.get('acao'),
                        subtitulo_localizador=row.get('subtitulo_localizador')
                    )

                    FatoDespesa.objects.create(
                        valor_pago=row['valor_pago'],
                        tempo=tempo_obj,
                        favorecido=favorecido_obj,
                        orgao=orgao_obj,
                        tipo_despesa=tipo_despesa_obj,
                        programa_governo=programa_governo_obj
                    )
            self.stdout.write(self.style.SUCCESS(
                'Dados carregados com sucesso no banco de dados!'))
        except Exception as e:
            self.stderr.write(self.style.ERROR(
                f'Ocorreu um erro durante a carga dos dados: {e}'))

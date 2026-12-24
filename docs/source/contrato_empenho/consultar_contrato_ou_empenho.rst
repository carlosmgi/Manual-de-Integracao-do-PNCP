Consultar Contrato/Empenho
==========================

Serviço que permite consultar um contrato ou empenho específico.

Detalhes da Requisição
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :width: 100%
   :widths: auto
   :header-rows: 1

   * - Endpoint
     - Método HTTP
   * - /v1/orgaos/{cnpj}/contratos/{ano}/{sequencial}
     - GET

Exemplo de Payload
~~~~~~~~~~~~~~~~~~

.. code-block:: json
  :linenos:
  
	Não se aplica

Exemplo Requisição (cURL)
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash
  :linenos:

	curl -k -X GET \
	  "${BASE_URL}/v1/orgaos/{cnpj}/contratos/{ano}/{sequencial}" \
	  -H "accept: */*"

Dados de Entrada
~~~~~~~~~~~~~~~~

.. note::

  Alimentar os parâmetros ``{cnpj}``, ``{ano}`` e ``{sequencial}`` na URL. 

.. list-table::
   :width: 100%
   :widths: 5 10 10 15 55
   :header-rows: 1
   :class: quebra-linha-ultima-coluna

   * - Id
     - Campo
     - Tipo
     - Obrigatório
     - Descrição
   * - 1
     - cnpj
     - Texto (14)
     - Sim
     - Cnpj do órgão do contrato ou empenho
   * - 2
     - ano
     - Inteiro
     - Sim
     - Ano do contrato ou empenho
   * - 3
     - sequencial
     - Inteiro
     - Sim
     - Sequencial do contrato ou empenho no PNCP; número sequencial gerado no momento que o contrato ou empenho foi inserido no PNCP

Dados de Retorno
~~~~~~~~~~~~~~~~

.. list-table::
   :width: 100%
   :widths: 5 25 15 55
   :header-rows: 1
   :class: quebra-linha-dois-ultima

   * - Id
     - Campo
     - Tipo
     - Descrição
   * - 1
     - numeroControlePNCP
     - String
     - Número de controle PNCP do contrato/empenho (id contrato PNCP)
   * - 2
     - sequencialContrato
     - Inteiro
     - Número sequencial do contrato ou empenho (gerado pelo PNCP)
   * - 3
     - numeroControlePNCPCompra
     - String
     - Número de controle PNCP da contratação relacionada (id contratação PNCP)
   * - 4
     - numeroContratoEmpenho
     - Texto (50)
     - Número do contrato ou empenho com força de contrato ou empenho
   * - 5
     - anoContrato
     - Inteiro
     - Ano do contrato ou empenho
   * - 6
     - tipoContrato
     - Objeto
     - Agrupador com os dados do tipo de contrato ou empenho
   * - 6.1
     - id
     - Inteiro
     - Código da tabela de domínio Tipo de contrato
   * - 6.2
     - nome
     - String
     - Nome do tipo de contrato
   * - 7
     - processo
     - Texto (50)
     - Número do processo
   * - 8
     - categoriaProcesso
     - Objeto
     - Agrupador com os dados da categoria do processo
   * - 8.1
     - id
     - Inteiro
     - Código da tabela de domínio Categoria
   * - 8.2
     - nome
     - String
     - Nome da categoria do processo
   * - 9
     - receita
     - Booleano
     - Receita ou despesa: True - Receita; False - Despesa
   * - 10
     - objetoContrato
     - Texto (5120)
     - Descrição do objeto do contrato ou empenho
   * - 11
     - informacaoComplementar
     - Texto (5120)
     - Informações complementares, se existirem
   * - 12
     - orgaoEntidade
     - Objeto
     - Dados do órgão/entidade do contrato ou empenho
   * - 12.1
     - cnpj
     - String
     - CNPJ do órgão referente ao contrato ou empenho
   * - 12.2
     - razaosocial
     - String
     - Razão social do órgão
   * - 12.3
     - poderId
     - String
     - Código do poder a que pertence o Órgão. L - Legislativo; E - Executivo; J - Judiciário
   * - 12.4
     - esferaId
     - String
     - Código da esfera a que pertence o Órgão. F - Federal; E - Estadual; M - Municipal; D - Distrital
   * - 13
     - unidadeOrgao
     - Objeto
     - Dados da unidade executora do órgão
   * - 13.1
     - codigoUnidade
     - String
     - Código da unidade executora
   * - 13.2
     - nomeUnidade
     - String
     - Nome da unidade executora
   * - 13.3
     - municipioId
     - Inteiro
     - Código IBGE do município
   * - 13.4
     - municipioNome
     - String
     - Nome do município
   * - 13.5
     - ufSigla
     - String
     - Sigla da UF
   * - 13.6
     - ufNome
     - String
     - Nome da UF
   * - 14
     - orgaoSubRogado
     - Objeto
     - Dados do órgão sub-rogado
   * - 14.1
     - cnpj
     - String
     - CNPJ do órgão
   * - 14.2
     - razaosocial
     - String
     - Razão social do órgão
   * - 14.3
     - poderId
     - String
     - Código do poder a que pertence o Órgão. L - Legislativo; E - Executivo; J - Judiciário
   * - 14.4
     - esferaId
     - String
     - Código da esfera a que pertence o Órgão. F - Federal; E - Estadual; M - Municipal; D - Distrital

   * - 15
     - unidadeSubRogada
     - Objeto
     - Dados da unidade sub-rogada
   * - 15.1
     - codigoUnidade
     - String
     - Código da unidade
   * - 15.2
     - nomeUnidade
     - String
     - Nome da unidade
   * - 16
     - tipoPessoa
     - Texto (2)
     - PJ - Pessoa jurídica; PF - Pessoa física; PE - Pessoa estrangeira
   * - 17
     - niFornecedor
     - Texto (30)
     - Número de identificação do fornecedor/arrematante; CNPJ, CPF ou identificador de empresa estrangeira
   * - 18
     - nomeRazaoSocialFornecedor
     - Texto (100)
     - Nome/razão social do fornecedor
   * - 19
     - tipoPessoaSubContratada
     - Texto (2)
     - PJ - Pessoa jurídica; PF - Pessoa física; PE - Pessoa estrangeira; Somente em caso de subcontratação;
   * - 20
     - niFornecedorSubContratado
     - Texto (30)
     - Número de identificação do fornecedor subcontratado; CNPJ, CPF ou identificador de empresa estrangeira; Somente em caso de subcontratação;
   * - 21
     - nomeFornecedorSubContratado
     - Texto (100)
     - Nome ou razão social do fornecedor subcontratado; Somente em caso de subcontratação;
   * - 22
     - valorInicial
     - Decimal (17,4)
     - Valor inicial do contrato/empenho. Precisão de até 4 dígitos decimais; Ex: 100.0001;
   * - 23
     - numeroParcelas
     - Inteiro
     - Número de parcelas
   * - 24
     - valorParcela
     - Decimal (17,4)
     - Valor da parcela
   * - 25
     - valorGlobal
     - Decimal (17,4)
     - Valor global do contrato
   * - 26
     - valorAcumulado
     - Decimal (17,4)
     - Valor acumulado
   * - 27
     - dataAssinatura
     - Data
     - Data de assinatura
   * - 28
     - dataVigenciaInicio
     - Data
     - Início da vigência
   * - 29
     - dataVigenciaFim
     - Data
     - Fim da vigência
   * - 30
     - numeroRetificacao
     - Inteiro
     - Número de retificações
   * - 31
     - usuarioNome
     - String
     - Sistema que enviou o contrato
   * - 32
     - dataPublicacaoPncp
     - Data/Hora
     - Data de publicação no PNCP
   * - 33
     - dataAtualizacao
     - Data/Hora
     - Última atualização
   * - 34
     - identificadorCipi
     - String
     - Identificador no CIPI
   * - 35
     - urlCipi
     - String
     - URL do CIPI
   * - :destaque-amarelo-claro:`36`
     - :destaque-amarelo-claro:`frutoAdesao`
     - :destaque-amarelo-claro:`Booleano`
     - :destaque-amarelo-claro:`Indica se é fruto de adesão`
   * - :destaque-amarelo-claro:`37`
     - :destaque-amarelo-claro:`numeroControlePncpAta`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Número de controle da ata relacionada`
   * - :destaque:`38`
     - :destaque:`temRemanejamento`
     - :destaque:`Boleano`
     - :destaque:`O remanejamento de quantidade em atas de registro de preços (SRP) é a transferência de saldos de itens entre órgãos participantes ou para não participantes (caronas), permitindo otimizar a compra. Deve ser autorizado pelo órgão gerenciador, respeitando limites legais e a anuência do fornecedor para garantir o equilíbrio econômico-financeiro. Indicador de Remanejamento (False-Não / True-Sim)`
   * - :destaque:`39`
     - :destaque:`emendaParlamentar`
     - :destaque:`Boleano`
     - :destaque:`Indicador de Emenda Parlamentar (False-Não / True-Sim)`
   * - :destaque-lilas-claro:`40`
     - :destaque-lilas-claro:`orgaoSucedido`
     - 
     - 	 
   * - :destaque-lilas-claro:`40.1`
     - :destaque-lilas-claro:`cnpj`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`CNPJ do órgão sucedido`
   * - :destaque-lilas-claro:`40.2`
     - :destaque-lilas-claro:`esferaId`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Esfera do órgão sucedido`
   * - :destaque-lilas-claro:`40.3`
     - :destaque-lilas-claro:`poderId`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Poder do órgão sucedido`	
   * - :destaque-lilas-claro:`40.4`
     - :destaque-lilas-claro:`nome`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Razão social do órgão sucedido`	
   * - :destaque-lilas-claro:`41`
     - :destaque-lilas-claro:`unidadeOrgaoSucedido`
     - 
     - 	 
   * - :destaque-lilas-claro:`41.1`
     - :destaque-lilas-claro:`codigo`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Código da unidade compradora sucedida`
   * - :destaque-lilas-claro:`41.2`
     - :destaque-lilas-claro:`nomeUnidade`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Nome da unidade compradora sucedida`
   * - :destaque-lilas-claro:`41.3`
     - :destaque-lilas-claro:`localidade`
     - 
     - 	
   * - :destaque-lilas-claro:`41.3.1`
     - :destaque-lilas-claro:`uf`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Unidade Federativa da unidade compradora sucedida`	 
   * - :destaque-lilas-claro:`41.3.2`
     - :destaque-lilas-claro:`nomeUnidade`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Municipio da unidade compradora sucedida`	 
   * - :destaque-lilas-claro:`41.3.3`
     - :destaque-lilas-claro:`codigoIbgeMunicipio`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Código Ibge do Municipio da unidade compradora sucedida`
   * - :destaque-lilas-claro:`42`
     - :destaque-lilas-claro:`anoCompraSucedido`
     - :destaque-lilas-claro:`Inteiro`
     - :destaque-lilas-claro:`Ano da compra sucedida`
   * - :destaque-lilas-claro:`43`
     - :destaque-lilas-claro:`sequencialCompraSucedido`
     - :destaque-lilas-claro:`Inteiro`
     - :destaque-lilas-claro:`Sequencial da compra sucedida`


Códigos de Retorno
~~~~~~~~~~~~~~~~~~

.. list-table::
   :width: 100%
   :widths: auto
   :header-rows: 1

   * - Código HTTP
     - Mensagem
     - Tipo
   * - 200
     - Ok
     - Sucesso
   * - 400
     - BadRequest
     - Erro
   * - 422
     - Unprocessable Entity
     - Erro
   * - 500
     - Internal Server Error
     - Erro
\

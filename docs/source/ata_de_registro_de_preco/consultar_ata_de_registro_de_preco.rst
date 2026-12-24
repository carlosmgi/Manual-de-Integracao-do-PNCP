Consultar Ata de Registro de Preço
==================================

Serviço que permite recuperar uma ata específica.

Detalhes da Requisição
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :width: 100%
   :widths: 50 15
   :header-rows: 1

   * - Endpoint
     - Método HTTP
   * - /v1/orgaos/{cnpj}/compras/{anoCompra}/{sequencialCompra}/atas/{sequencialAta}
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

	curl -X GET \
	  "${BASE_URL}/v1/orgaos/00394460000141/compras/2021/1/atas/1" \
	  -H "Accept: */*"

Dados de entrada
~~~~~~~~~~~~~~~~

.. note::
   Alimentar os parâmetros ``{cnpj}``, ``{anoCompra}``, ``{sequencialCompra}`` e ``{sequencialAta}`` na URL.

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
     - CNPJ do órgão originário da contratação informado na inclusão (proprietário da contratação)

   * - 2
     - anoCompra
     - Inteiro
     - Sim
     - Ano da contratação

   * - 3
     - sequencialCompra
     - Inteiro
     - Sim
     - Sequencial da contratação no PNCP; número sequencial gerado no momento que a contratação foi inserida no PNCP

   * - 4
     - sequencialAta
     - Inteiro
     - Sim
     - Sequencial da ata no PNCP; número sequencial gerado no momento que a ata foi inserida no PNCP

Dados de retorno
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
     - numeroAtaRegistroPreco
     - Texto (50)
     - Número da Ata no sistema de origem

   * - 2
     - anoAta
     - Inteiro
     - Ano da Ata

   * - 3
     - dataAssinatura
     - Data
     - Data de assinatura da Ata

   * - 4
     - dataVigenciaInicio
     - Data
     - Data de início de vigência da Ata

   * - 5
     - dataVigenciaFim
     - Data
     - Data de fim de vigência da Ata

   * - 6
     - dataCancelamento
     - Data
     - Data de cancelamento da Ata

   * - 7
     - cancelado
     - Booleano
     - Indicador de cancelamento da Ata

   * - 8
     - dataPublicacaoPncp
     - Data
     - Data da publicação da Ata no PNCP

   * - 9
     - dataInclusao
     - Data
     - Data da inclusão do registro da Ata no PNCP

   * - 10
     - dataAtualizacao
     - Data
     - Data da última atualização do registro da Ata

   * - 11
     - sequencialAta
     - Inteiro
     - Número sequencial da Ata, gerado pelo PNCP

   * - 12
     - numeroControle
     - String
     - Número de Controle PNCP da Ata

   * - 13
     - localCompra
     - String
     - Município e Estado referente à contratação

   * - 14
     - orgaoCompra
     - String
     - Órgão referente à contratação

   * - 15
     - orgaoSubRogadoCompra
     - String
     - Órgão sub-rogado referente à contratação

   * - 16
     - modalidadeNome
     - String
     - Modalidade referente à contratação

   * - 17
     - objetoCompra
     - String
     - Descrição do objeto referente à contratação

   * - 18
     - informacaoComplementarCompra
     - String
     - Informação complementar do objeto referente à contratação

   * - 19
     - dataAtualizacaoGlobal
     - Data
     - Data da última atualização global do registro da Ata considerando seus dependentes (documento da ata)

   * - 20
     - usuarioNome
     - Texto
     - Nome da plataforma que publicou a Ata no PNCP
   * - 21
     - possibilidadeAdesao
     - Booleano
     - Indicador se a Ata permite adesão de não participantes (False = Não / True = Sim)
   * - :destaque-amarelo-claro:`22`
     - :destaque-amarelo-claro:`numeroControlePNCPSucedido`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Número de controle da ata sucedida`
   * - :destaque-amarelo-claro:`23`
     - :destaque-amarelo-claro:`orgaoSucedido`
     - 
     - 	 
   * - :destaque-amarelo-claro:`23.1`
     - :destaque-amarelo-claro:`cnpj`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`CNPJ do órgão sucedido`
   * - :destaque-amarelo-claro:`23.2`
     - :destaque-amarelo-claro:`esferaId`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Esfera do órgão sucedido`
   * - :destaque-amarelo-claro:`23.3`
     - :destaque-amarelo-claro:`poderId`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Poder do órgão sucedido`	
   * - :destaque-amarelo-claro:`23.4`
     - :destaque-amarelo-claro:`nome`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Razão socoal do órgão sucedido`	 
   * - :destaque-amarelo-claro:`24`
     - :destaque-amarelo-claro:`sequencialAtaSucedido`
     - :destaque-amarelo-claro:`Inteiro`
     - :destaque-amarelo-claro:`Sequencial da ata sucedida no PNCP; número sequencial gerado no momento que a ata foi inserida no PNCP`	 
   * - :destaque-amarelo-claro:`25`
     - :destaque-amarelo-claro:`unidadeOrgaoSucedido`
     - 
     - 	 
   * - :destaque-amarelo-claro:`25.1`
     - :destaque-amarelo-claro:`codigo`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Código da unidade compradora sucedida`
   * - :destaque-amarelo-claro:`25.2`
     - :destaque-amarelo-claro:`nomeUnidade`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Nome da unidade compradora sucedida`
   * - :destaque-amarelo-claro:`25.3`
     - :destaque-amarelo-claro:`localidade`
     - 
     - 	
   * - :destaque-amarelo-claro:`25.3.1`
     - :destaque-amarelo-claro:`uf`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Unidade Federativa da unidade compradora sucedida`	 
   * - :destaque-amarelo-claro:`25.3.2`
     - :destaque-amarelo-claro:`uf`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Municipio da unidade compradora sucedida`	 
   * - :destaque-amarelo-claro:`25.3.3`
     - :destaque-amarelo-claro:`codigoIbgeMunicipio`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Código Ibge do Municipio da unidade compradora sucedida`	 	 

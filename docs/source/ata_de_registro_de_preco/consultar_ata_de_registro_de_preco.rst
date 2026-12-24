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
   * - :destaque-amarelo-claro:`21`
     - :destaque-amarelo-claro:`possibilidadeAdesao`
     - :destaque-amarelo-claro:`Booleano`
     - :destaque-amarelo-claro:`Indicador se a Ata permite adesão de não participantes (False = Não / True = Sim)`
   * - :destaque-lilas-claro:`22`
     - :destaque-lilas-claro:`numeroControlePNCPSucedido`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Número de controle da ata sucedida`
   * - :destaque-lilas-claro:`23`
     - :destaque-lilas-claro:`orgaoSucedido`
     - 
     - 	 
   * - :destaque-lilas-claro:`23.1`
     - :destaque-lilas-claro:`cnpj`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`CNPJ do órgão sucedido`
   * - :destaque-lilas-claro:`23.2`
     - :destaque-lilas-claro:`esferaId`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Esfera do órgão sucedido`
   * - :destaque-lilas-claro:`23.3`
     - :destaque-lilas-claro:`poderId`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Poder do órgão sucedido`	
   * - :destaque-lilas-claro:`23.4`
     - :destaque-lilas-claro:`nome`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Razão social do órgão sucedido`	 
   * - :destaque-lilas-claro:`24`
     - :destaque-lilas-claro:`sequencialAtaSucedido`
     - :destaque-lilas-claro:`Inteiro`
     - :destaque-lilas-claro:`Sequencial da ata sucedida no PNCP; número sequencial gerado no momento que a ata foi inserida no PNCP`	 
   * - :destaque-lilas-claro:`25`
     - :destaque-lilas-claro:`unidadeOrgaoSucedido`
     - 
     - 	 
   * - :destaque-lilas-claro:`25.1`
     - :destaque-lilas-claro:`codigo`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Código da unidade compradora sucedida`
   * - :destaque-lilas-claro:`25.2`
     - :destaque-lilas-claro:`nomeUnidade`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Nome da unidade compradora sucedida`
   * - :destaque-lilas-claro:`25.3`
     - :destaque-lilas-claro:`localidade`
     - 
     - 	
   * - :destaque-lilas-claro:`25.3.1`
     - :destaque-lilas-claro:`uf`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Unidade Federativa da unidade compradora sucedida`	 
   * - :destaque-lilas-claro:`25.3.2`
     - :destaque-lilas-claro:`nomeUnidade`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Municipio da unidade compradora sucedida`	 
   * - :destaque-lilas-claro:`25.3.3`
     - :destaque-lilas-claro:`codigoIbgeMunicipio`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Código Ibge do Municipio da unidade compradora sucedida`	 	 


Códigos de Retorno
~~~~~~~~~~~~~~~~~~

.. list-table::
   :width: 100%
   :widths: 10 25 25
   :header-rows: 1

   * - Código HTTP
     - Mensagem
     - Tipo

   * - :destaque-lilas-claro:`200`
     - :destaque-lilas-claro:`Ok`
     - :destaque-lilas-claro:`Sucesso`
   * - :destaque-lilas-claro:`400`
     - :destaque-lilas-claro:`BadRequest`
     - :destaque-lilas-claro:`Erro`
   * - :destaque-lilas-claro:`422`
     - :destaque-lilas-claro:`Unprocessable Entity`
     - :destaque-lilas-claro:`Erro`
   * - :destaque-lilas-claro:`500`
     - :destaque-lilas-claro:`Internal Server Error`
     - :destaque-lilas-claro:`Erro`


Alterar Número de Controle de Contratação e Atas
================================================

  O serviço permite a atualização do CNPJ e da unidade da contratação em casos de sucessão do órgão/entidade, gerando um novo número de controle para a contratação e para as atas de registro de preços vinculadas. A operação deve manter a rastreabilidade dos identificadores anteriores e atualizar os relacionamentos e os índices de busca.

Detalhes da Requisição
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :width: 100%
   :widths: auto
   :header-rows: 1

   * - Endpoint
     - Método HTTP
   * - /v1/orgaos/{cnpj}/compras/{ano}/{sequencial}/retificar-chave
     - PATCH
	 

Exemplo de Payload
~~~~~~~~~~~~~~~~~~

.. code-block:: json
  :linenos:
  :emphasize-lines: 1-5

  {
    "cnpjOrgaoSucessor": "string",
    "codigoUnidadeSucessora": "string",
    "justificativa": "string"
  }

Exemplo Requisição (cURL)
~~~~~~~~~~~~~~~~~~~~~~~~~

Enviando como arquivo:

.. code-block:: bash
  :linenos:
  :emphasize-lines: 1-5

	curl -k -X PATCH \
	  --header "Authorization: Bearer access_token" \
	  "${BASE_URL}/v1/orgaos/10000000000003/compras/2021/1/retificar-chave" \
	  -H "accept: */*" \
	  -H "Content-Type: application/json"

Dados de Entrada
~~~~~~~~~~~~~~~~

.. note::
   Alimentar os parâmetros ``cnpj``, ``ano`` e ``sequencial`` na URL.

.. list-table::
   :widths: 5 25 10 10 55
   :header-rows: 1

   * - Id
     - Campo
     - Tipo
     - Obrigatório
     - Descrição
   * - :destaque-amarelo-claro:`1`
     - :destaque-amarelo-claro:`cnpjOrgaoSucessor`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Sim`
     - :destaque-amarelo-claro:`CNPJ do órgão sucessor da contratação.`
   * - :destaque-amarelo-claro:`2`
     - :destaque-amarelo-claro:`codigoUnidadeSucessora`
     - :destaque-amarelo-claro:`String`
     - :destaque-amarelo-claro:`Sim`
     - :destaque-amarelo-claro:`Código da unidade compradora sucessora da contratação.`
   * - :destaque-amarelo-claro:`3`
     - :destaque-amarelo-claro:`justificativa`
     - :destaque-amarelo-claro:`Texto (255)`
     - :destaque-amarelo-claro:`Sim`
     - :destaque-amarelo-claro:`Motivo/justificativa para a alteração do número de controle da Contratação e Ata`

	 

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
     - OK
     - Sucesso
   * - 400
     - Bad Request
     - Erro
   * - 422
     - Unprocessable Entity
     - Erro
   * - 500
     - Internal Server Error
     - Erro

\

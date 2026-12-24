Alterar Número de Controle do Contrato/Empenho
================================================

  O serviço permite a atualização do CNPJ do órgão/entidade e da unidade executora de contratos ou empenhos em casos de sucessão institucional, emitindo um novo número de controle PNCP. A operação mantém a rastreabilidade do identificador anterior, o histórico e os vínculos com a contratação e a ata de registro de preços, além de reindexar o registro na busca.

Detalhes da Requisição
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :width: 100%
   :widths: auto
   :header-rows: 1

   * - Endpoint
     - Método HTTP
   * - /v1/orgaos/{cnpj}/contratos/{ano}/{sequencial}/retificar-chave
     - PATCH
	 

Exemplo de Payload
~~~~~~~~~~~~~~~~~~

.. code-block:: json
  :linenos:
  :emphasize-lines: 1-5

  {
    "cnpjSucessor": "string",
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
	  "${BASE_URL}/v1/orgaos/10000000000003/contratos/2021/1/retificar-chave" \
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
   * - :destaque-lilas-claro:`1`
     - :destaque-lilas-claro:`cnpjSucessor`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Sim`
     - :destaque-lilas-claro:`CNPJ do órgão sucessor do contrato/empenho.`
   * - :destaque-lilas-claro:`2`
     - :destaque-lilas-claro:`codigoUnidadeSucessora`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Sim`
     - :destaque-lilas-claro:`Código da unidade executora sucessora do contrato/empenho.`
   * - :destaque-lilas-claro:`3`
     - :destaque-lilas-claro:`justificativa`
     - :destaque-lilas-claro:`Texto (255)`
     - :destaque-lilas-claro:`Sim`
     - :destaque-lilas-claro:`Motivo/justificativa para a alteração do número de controle do contrato/empenho`

	 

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

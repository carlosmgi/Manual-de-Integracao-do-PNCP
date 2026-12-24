Retificar Parcialmente Parte Envolvida em Ata de Registro de Preço
==================================================================

O serviço permite retificar parcialmente os dados de uma parte envolvida em uma Ata de Registro de Preços publicada no PNCP.

Detalhes da Requisição
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :width: 100%
   :widths: 50 15
   :header-rows: 1

   * - Endpoint
     - Método HTTP
   * - /v1/orgaos/{cnpj}/compras/{anoCompra}/{sequencialCompra}/atas/{sequencialAta}/partesenvolvidas/{cnpjOrgao}/{codUnidade}/{tipoParteEnvolvida}
     - PATCH

Exemplo de Payload
~~~~~~~~~~~~~~~~~~

Para retificação dos dados da ata:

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

.. code-block:: bash
   :linenos:
   :emphasize-lines: 1-5

   curl -X 'PATCH' '${BASE_URL}/v1/orgaos/00394460000141/compras/2021/1/atas/1/partesenvolvidas/00394460000171/001/2' \
     -H 'accept: */*' \
     -H 'Authorization: Bearer <TOKEN_AUTORIZACAO>' \
     -H 'Content-Type: application/json' \
     -d '@/home/objeto.json'

Dados de entrada
~~~~~~~~~~~~~~~~

.. note::
   Alimentar os parâmetros ``{cnpj}``, ``{anoCompra}``, ``{sequencialCompra}`` , ``{sequencialAta}``, ``{cnpjOrgao}``, ``{codUnidade}`` e ``{tipoParteEnvolvida}``   na URL.

.. list-table::
   :width: 100%
   :widths: 5 25 10 15 55
   :header-rows: 1

   * - Id
     - Campo
     - Tipo
     - Obrigatório
     - Descrição

   * - :destaque-lilas-claro:`1`
     - :destaque-lilas-claro:`cnpjSucessor`
     - :destaque-lilas-claro:`Texto (14)`
     - :destaque-lilas-claro:`Sim`
     - :destaque-lilas-claro:`CNPJ do órgão sucessor`
   * - :destaque-lilas-claro:`2`
     - :destaque-lilas-claro:`codigoUnidadeSucessora`
     - :destaque-lilas-claro:`String`
     - :destaque-lilas-claro:`Sim`
     - :destaque-lilas-claro:`Código da unidade sucessora`
   * - :destaque-lilas-claro:`3`
     - :destaque-lilas-claro:`justificativa`
     - :destaque-lilas-claro:`Texto (255)`
     - :destaque-lilas-claro:`Sim`
     - :destaque-lilas-claro:`Motivo/justificativa para a alteração da parte envolvida na Ata`    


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
     

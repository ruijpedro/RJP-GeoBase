# GeoBase nacional — fase inicial

Âmbito: Portugal continental (PT-CONT, identificador interno), Açores (PT-20) e Madeira (PT-30). O catálogo contém referências oficiais, não ficheiros já importados. Para cada edição confirmar extensão real, licença, resolução, datum vertical, data e direitos de distribuição. DGT: https://www.dgterritorio.gov.pt/dados-abertos. A cobertura nacional de detalhe não está comprovada; o serviço LNEG 30 m serve apenas para reconhecimento.

## Preparar um índice offline de MDT
1. Obter GeoTIFF de terreno (não MDS) das fontes oficiais e colocar numa pasta local fora do Git.
2. Criar records.json com uma lista de objetos: path (relativo à pasta), sourceId (do catálogo), license, licenseEvidence (URL ou referência de autorização), redistributionAllowed (true apenas com autorização), edition e verticalDatum (metadados oficiais, nunca presumir).
3. Instalar rasterio e executar:
```sh
python -m pip install rasterio
python scripts/build_terrain_manifest.py --root /dados/mdt --records records.json --output manifest.json
node --test tests/terrain-index.test.mjs
```
4. Distribuir manifest.json e os tiles autorizados por armazenamento separado, conferindo SHA-256 antes da instalação. Não incluir os rasters nacionais na APK ou no Git. O cliente src/terrain-index.mjs seleciona tiles candidatos por GPS; confirmar pixel válido e datum antes de utilizar valores.

## Validação ainda necessária
- Confirmar limites reais por polígono de cobertura, lacunas e duplicados; bbox não prova cobertura.
- Implementar download por área, cache, validação dos checksums e amostragem com transformação de CRS e datum.
- Integrar COS, hidrografia e bacias oficiais (catálogo inicial, importação vetorial por implementar); validar licenças regionais.
- Calibrar IDF por região; não usar parâmetros continentais nas ilhas sem validação.
- Confirmar cotas de soleira, passagens hidráulicas e talvegues por levantamento local. MDT de 30 m nunca para dimensionamento de pormenor.
- Integrar e testar no código-fonte da Hidráulica antes de publicar OTA.

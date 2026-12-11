# OUD ROYALE — Site para Netlify

## Publicação manual
Extraia este ZIP e envie a pasta **dist** para o upload manual da Netlify. Dentro dela estão index.html, as demais páginas e a pasta assets. Preserve essa estrutura.

## GitHub integrado à Netlify
Envie o conteúdo do projeto extraído para a raiz de um repositório próprio da OUD ROYALE. Diretório de publicação: dist. Comando de build: python3 build_dist.py. O arquivo netlify.toml já define os dois — ao enviar um netlify.toml novo, mantenha a linha `command = "python3 build_dist.py"`, senão as atualizações não são publicadas. O script monta a pasta dist a partir dos arquivos e ZIPs da raiz a cada deploy.
Para muitos arquivos, use GitHub Desktop ou git, evitando o limite de arquivos do upload pelo navegador. Não envie o ZIP fechado ao repositório como substituto do site.

## Edição
Cada categoria/marca tem um arquivo HTML próprio. Os estilos, scripts e imagens ficam em dist/assets. Ao atualizar, publique a pasta completa. Não exclua imagens: os HTML e os dados dos catálogos dependem dos caminhos locais.

## Conteúdo preservado
Inclui a página inicial, páginas institucionais e os catálogos existentes, além de Ard Al Zaafaran, Rayhaan, Swiss Arabian, Veola e Veola Saúde. Preserva os textos, preços e filtros dos arquivos de origem. Não atualiza preços nem cria novas promessas comerciais.

## Imagens
O segundo ZIP contém cópias das fotos organizadas por marca e nome de produto. O arquivo indice-imagens.csv relaciona cada nome ao caminho usado no site. Essa pasta é para consulta/uso comercial e não precisa ser enviada à Netlify: as imagens necessárias já estão em dist/assets.

## Domínio
O pacote não altera DNS, domínio ou e-mail. Depois da publicação, associe o domínio desejado nas configurações da Netlify.


## Acesso de revendas
Faixa no topo de todas as 21 páginas principais com botão REVENDAS CLICK, abrindo https://oroyaleimportadora.shopping.marketup.com/ em nova aba. Cores verde e dourado da OUD ROYALE, com adaptação para celular. O link de atendimento comercial foi mantido. Publique a pasta dist completa, preservando as subpastas. O estilo da faixa fica em revendas.css, na raiz do repositório.

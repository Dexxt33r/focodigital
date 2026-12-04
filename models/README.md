# Modelos 3D — Foco Digital

## Milkshake Açaí Dutop

- `milkshake_acai_dutop.glb`: modelo web e Android.
- `milkshake_acai_dutop.usdz`: modelo Apple Quick Look para iPhone/iPad.
- `milkshake_textures/`: texturas de chocolate/creme, copo, canudo e rótulo.
- `build_milkshake.py`: script de geração procedural do modelo e exportação GLB/USDZ.

O modelo é uma interpretação 3D feita a partir da fotografia fornecida: copo PET transparente e afunilado, tampa translúcida, canudo branco/vermelho, milkshake em camadas de chocolate e creme, condensação e rótulo AÇAÍ DUTOP. Dimensões aproximadas: 10 cm de diâmetro máximo e 21 cm de altura total com canudo. A textura do rótulo é uma reconstrução gráfica inspirada na foto, não uma reprodução vetorial exata da marca.

## Hambúrguer com fritas — demonstração do cardápio

- `burger-with-fries.glb`: arquivo original de alta qualidade, exportado pelo Blender.
- `burger-with-fries.webp.glb`: versão otimizada usada no site.
- `burger.glb` / `burger.usdz`: modelo anterior, mantido como alternativa.

O hambúrguer original contém materiais PBR separados para pão tostado, molho, gergelim, tomate, queijo, batata, carne, miolo e alface. A versão otimizada mantém as malhas e texturas em 2048 px, convertidas para WebP e com remoção de dados não utilizados. O arquivo web passou de aproximadamente 21,05 MB para 432,6 KB (redução aproximada de 98%), sem simplificação da geometria.

O site carrega o visualizador e o GLB somente quando a pessoa toca no botão de demonstração, reduzindo o peso inicial da página. O arquivo original continua disponível para futuras edições e reexportações.

## Observações comerciais

O modelo é uma demonstração visual. Para um restaurante real, produzir o 3D a partir de fotos e medidas do prato servido, validar a aparência com o cliente e ajustar a escala antes da publicação. Não apresentar um modelo de demonstração como se fosse o prato real de um estabelecimento.

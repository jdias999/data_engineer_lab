import pandas as pd

cat = pd.read_csv("/dados/catalogo_2x.csv")
 
exatas = cat[cat.duplicated()]
cat_sem = cat.drop_duplicates()
 
cat_final = cat_sem.sort_values("coletado_em").drop_duplicates(subset="id", keep="last")
antigas = cat_sem[~cat_sem.index.isin(cat_final.index)] #pega todas as linhas de cat_sem cujo índice 
#(index) não (~) está presente no índice de cat_final
 
removidas = pd.concat([
    exatas.assign(motivo="exata"),
    antigas.assign(motivo="versao_antiga"),
])

assert len(cat) == len(cat_final) + len(removidas)
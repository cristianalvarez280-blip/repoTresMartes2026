from funciones import registrar_grupo,evaluar_grupo

#llamemos y utilcemos la funcion registrar_grupo
equipo_uno=registrar_grupo("equipo 1",5)

resultado_uno=evaluar_grupo(equipo_uno,[8,9,7,6,10],[9,8,7,6,5],[10,9,8,7,6])

#evaluemos el grupo
notas_eficiencia=[]
notas_estabilidad=[]
notas_modelo=[]

nota_final=evaluar_grupo(equipo_uno,notas_eficiencia,notas_estabilidad,notas_modelo)
print(f"Nota final del equipo 1: {nota_final}")

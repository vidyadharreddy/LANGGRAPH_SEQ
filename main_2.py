from langgraph.graph import StateGraph, START, END


#from LANGGRAPH_SEQ.src.convert import Temp_convert
from src.convert import Temp_convert, c_to_f
from src.whether_detect import label_temperature

graph=StateGraph(Temp_convert)


graph.add_node("c_to_f", c_to_f)
graph.add_node("label_temperature", label_temperature)
graph.add_edge(START, "c_to_f")
graph.add_edge("c_to_f", "label_temperature")
graph.add_edge("label_temperature", END)
wf=graph.compile()
temp=input("Enter the temperature in Celsius: ")

res=wf.invoke({"temp_celcius": float(temp)})
#print(res["temp_fahrenheit"])
print(res)

graph.compile()
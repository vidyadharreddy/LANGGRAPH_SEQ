from langgraph.graph import StateGraph, START, END


#from LANGGRAPH_SEQ.src.convert import Temp_convert
from src.convert import Temp_convert, c_to_f

graph=StateGraph(Temp_convert)


graph.add_node("c_to_f", c_to_f)
graph.add_edge(START, "c_to_f")
graph.add_edge("c_to_f", END)
wf=graph.compile()

res=wf.invoke({"temp_celcius": 25})
#print(res["temp_fahrenheit"])
print(res)

graph.compile()
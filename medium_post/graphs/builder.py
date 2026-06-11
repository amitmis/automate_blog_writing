from langgraph.graph import StateGraph,START,END
from medium_post.graphs.nodes import BlogNodes
from medium_post.state.blog_state import BlogState

def build_workflow():

    blog_nodes = BlogNodes()

    graph = StateGraph(BlogState)
    graph.add_node("planner",blog_nodes.planner)
    graph.add_node("select_section", blog_nodes.select_section)
    graph.add_node("research",blog_nodes.research)
    graph.add_node("writer",blog_nodes.writer)
    graph.add_node("increment_section", blog_nodes.increment_section)

    # add edges
    graph.add_edge(START,'planner')
    graph.add_edge('planner','select_section')
    graph.add_edge('select_section','research')
    # graph.add_edge('select_section','increment_section')
    # graph.add_edge('research','increment_section')
    graph.add_edge('research','writer')
    # graph.add_edge('writer',END)
    graph.add_edge('writer','increment_section')
    

    # graph.add_conditional_edges('research',blog_nodes.section_status,{'next_section':'select_section','completed':END})
    graph.add_conditional_edges('increment_section',blog_nodes.section_status,{'next_section':'select_section','completed':END})
    # graph.add_edge('writer',END)



    workflow=graph.compile()
    return workflow
from agent.constants import DESCRIPTION
from agent.enums import ToolType

TOOLS = {
    ToolType.CALCULATOR: {
        DESCRIPTION: "Useful for solving mathematical calculations"
    },
    ToolType.RAG:{
        DESCRIPTION: "Useful for answering questions about user's background"
    }
}
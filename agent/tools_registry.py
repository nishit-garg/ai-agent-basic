from agent.constants import DESCRIPTION, FUNCTION, PARAMETERS, EXPRESSION, FILE_NAME
from agent.enums import ToolType
from agent.tools.calculator_tool import calculator_tool
from agent.tools.file_reader_tool import read_file
from agent.tools.time_tool import current_time_tool

TOOLS = {
    ToolType.CALCULATOR: {
        DESCRIPTION: """
        Useful for solving:
         - mathematical calculations
         - arithmetic operations
         - solving equations 
         """,
        FUNCTION: calculator_tool,
        PARAMETERS: {
            EXPRESSION: "string"
        }
    },

    ToolType.RAG:{
        DESCRIPTION: """Useful for:
         - answering questions about user's background
         - answering questions from stored notes
         """,
        PARAMETERS: {}
    },

    ToolType.TIME:{
        DESCRIPTION: "Useful for answering:current date and time questions like what is the current date or time",
        FUNCTION: current_time_tool,
        PARAMETERS: {}
    },

    ToolType.FILE_READER:{
        DESCRIPTION: """Useful for:
         - reading files
         - opening text files
         - viewing logs
         """,
        FUNCTION: read_file,
        PARAMETERS: {
            FILE_NAME: "string"
        }
    }
}
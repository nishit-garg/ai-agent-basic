from agent.constants import DESCRIPTION, FUNCTION
from agent.enums import ToolType
from agent.tools.calculator_tool import calculator_tool
from agent.tools.file_reader_tool import read_file
from agent.tools.time_tool import current_time_tool

TOOLS = {
    ToolType.CALCULATOR: {
        DESCRIPTION: "Useful for solving mathematical calculations",
        FUNCTION: calculator_tool

    },
    ToolType.RAG:{
        DESCRIPTION: "Useful for answering questions about user's background"
    },
    ToolType.TIME:{
        DESCRIPTION: "Useful for answering current date and time questions like what is the current date or time",
        FUNCTION: current_time_tool
    },
    ToolType.FILE_READER:{
        DESCRIPTION: "Useful for reading files; oening text files; viewing logs",
        FUNCTION: read_file
    }
}
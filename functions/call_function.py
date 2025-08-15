from google.genai import types
from functions.references import references
from config import CWD

def call_function(function_call_part: types.FunctionCall, verbose=False):

    f_n = function_call_part.name
    f_a = function_call_part.args.copy()
    f_a["working_directory"] = CWD

    if verbose:
        print(f"Calling function: {f_n}({f_a})")
    else:
        print(f" - Calling function: {f_n}")

    if f_n in references.keys():
        try:
            output = references[f_n](**f_a)

            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=f_n,
                        response={"result": output},
                    )
                ],
            )

        except Exception as e:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=f_n,
                        response={"error": f"Function '{f_n}' failed: {e}"},
                    )
                ],
            )
        
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=f_n,
                    response={"error": f"Unknown function: {f_n}"},
                )
            ],
        )

    

    

## This shows you how you can reuse a method

import srp_summarize #Imports the whole file, . access the methods
#from srp_summarize import display_result,parse_input,summarize_data

uncleaned_string = "10,20,0,5,6,100"
#parse_input(uncleaned_string)

cleaned_string = srp_summarize.parse_input(uncleaned_string)
print(cleaned_string)
summarized_results = srp_summarize.summarize_data(cleaned_string)
print(summarized_results)
display_result = srp_summarize.display_result(summarized_results)
print(display_result)
#Write out the function
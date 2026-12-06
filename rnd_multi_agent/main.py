from agents.main_agent.agent import main_agent



def main():
    query = '''
        write a short article, on how to clear Claude CCA-F certification and save the article as well formatted .md in ./resources/ path 
        with file name claude_ccaf_guideline_<current_date>_<count>.md, where current date is date string, 
        and count is int start with 0 and if file already exists for same date increase the last count
        '''
    
    print(main_agent(query))
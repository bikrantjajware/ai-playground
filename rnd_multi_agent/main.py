from agents.main_agent.agent import main_agent


RESOURCE_PATH = '/Users/bikrant/projects/ai/ai_agent_playground/rnd_multi_agent/resources/'


def main():
    query = f'''
        write a short article, on how to clear Claude CCA-F certification and save the article as well formatted .md at {RESOURCE_PATH} path 
        with file name claude_ccaf_guideline_<current_date>_<count>.md, where current date is date string, 
        and count is int start with 0 and if file already exists for same date increase the last count
        '''
    
    print(main_agent(query))


main() 
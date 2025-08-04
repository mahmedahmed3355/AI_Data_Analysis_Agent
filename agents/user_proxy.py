from autogen import UserProxyAgent


user_proxy = UserProxyAgent(
    name="user_proxy",
    human_input_mode="NEVER",  # يمكن تغييره إلى ALWAYS أو TERMINAL إذا أردت تدخل يدوي
    max_consecutive_auto_reply=3,
    is_termination_msg=lambda x: "terminate" in x.get("content", "").lower(),
    code_execution_config={
        "work_dir": "workspace",  # د
        "use_docker": False       #
    }
)


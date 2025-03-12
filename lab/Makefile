NAME = fundies1-synth-lab
API_KEY := $(shell cat API_KEY)

all:
	rm -rf $(NAME) $(NAME).zip
	mkdir $(NAME)
	cp -r ../synth starter.py dotenv.py $(NAME)
	rm -rf $(NAME)/synth/examples
	rm -rf $(NAME)/synth/test
	rm -rf $(NAME)/synth/__pycache__
	rm -rf $(NAME)/synth/lib/__pycache__
	perl -pi -e 's/API_KEY_GOES_HERE/$(API_KEY)/g' $(NAME)/starter.py
	zip -r $(NAME).zip $(NAME)/

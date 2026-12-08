from cnnClassifier import logger
from cnnClassifier.components.model_training import Training
from cnnClassifier.config.configuration import ConfigurationManager


class ModelTrainingPipeline:
    def __init__(self):
        pass

    def main(self):
        config = ConfigurationManager()
        training_config = config.get_training_config()
        training = Training(config=training_config)
        training.get_base_model()
        training.train_valid_generator()
        training.train()



if __name__ == "__main__":
    try:
        logger.info("*******************")
        logger.info(">>>>>>>>>>>>>>>> Model Training Startes <<<<<<<<<<<<<<<<<")
        obj = ModelTrainingPipeline()
        obj.main()
        logger.info(">>>>>>>>>>>>>>>>>> Model Training Completed <<<<<<<<<<<<<<<<<")
    except Exception as e:
        logger.exception(e)
        raise e
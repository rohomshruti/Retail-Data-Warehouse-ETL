
# Import Python's logging module
import logging

# Import ETL functions
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data


# Configure logging to save messages in the logs folder
logging.basicConfig(
    filename="logs/etl_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Create a logger for this pipeline
logger = logging.getLogger(__name__)


def main():

    try:
        # Display pipeline start message
        print("========== RETAIL ETL PIPELINE ==========")
        logger.info("ETL pipeline started")

        # Step 1: Extract data from CSV
        raw_data = extract_data()
        logger.info("Data extraction completed. Records: %d", len(raw_data))

        # Step 2: Clean and transform the data
        cleaned_data = transform_data(raw_data)
        logger.info("Data transformation completed. Records: %d", len(cleaned_data))

        # Step 3: Load cleaned data into MySQL
        load_data(cleaned_data)
        logger.info("Data loading completed. Records: %d", len(cleaned_data))

        # Display completion message
        print("\n========== ETL PIPELINE COMPLETED ==========")
        logger.info("ETL pipeline completed successfully")

    except Exception:
        # Record any error that occurs during execution
        logger.exception("ETL pipeline failed")
        print("ETL pipeline failed! Check the log file for details.")


# Execute the main function
if __name__ == "__main__":
    main()

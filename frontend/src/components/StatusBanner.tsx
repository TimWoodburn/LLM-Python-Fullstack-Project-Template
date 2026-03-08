interface Props {
    isHealthy: boolean;
}

export const StatusBanner = ({ isHealthy }: Props) => {
    return (
        <div id="status-banner" style={{ padding: "10px", margin: "10px 0", backgroundColor: isHealthy ? "green" : "red", color: "white" }}>
            Data Service Status: {isHealthy ? "OK" : "Error"}
        </div>
    );
};

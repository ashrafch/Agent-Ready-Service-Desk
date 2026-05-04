import { Button, Group, NumberInput, Paper, Select, SimpleGrid, Table, Text, Textarea, TextInput, Title } from '@mantine/core';
import { useForm } from '@mantine/form';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

import { api } from '../api/client';
import { StateView } from '../components/StateView';

export function InterventionsPage() {
  const queryClient = useQueryClient();
  const interventions = useQuery({ queryKey: ['interventions'], queryFn: api.interventions });
  const form = useForm({
    initialValues: {
      customer_id: 1,
      machine_id: 1,
      title: '',
      status: 'draft',
      raw_notes: '',
      hours_used: 0,
      technician_name: '',
    },
  });
  const createIntervention = useMutation({
    mutationFn: api.createIntervention,
    onSuccess: () => {
      form.reset();
      queryClient.invalidateQueries({ queryKey: ['interventions'] });
    },
  });
  const generateReport = useMutation({
    mutationFn: api.generateReport,
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['interventions'] }),
  });

  return (
    <>
      <div className="pageHeader">
        <div>
          <Title order={2}>Interventions</Title>
          <Text c="dimmed">Technical work records and deterministic report generation.</Text>
        </div>
      </div>
      <Paper withBorder p="md" radius="sm" mb="md">
        <form onSubmit={form.onSubmit((values) => createIntervention.mutate(values))}>
          <SimpleGrid cols={{ base: 1, md: 3 }}>
            <NumberInput label="Customer ID" min={1} required {...form.getInputProps('customer_id')} />
            <NumberInput label="Machine ID" min={1} {...form.getInputProps('machine_id')} />
            <TextInput label="Title" required {...form.getInputProps('title')} />
            <Select
              label="Status"
              data={['draft', 'open', 'pending_approval', 'completed', 'cancelled']}
              {...form.getInputProps('status')}
            />
            <NumberInput label="Hours used" min={0} {...form.getInputProps('hours_used')} />
            <TextInput label="Technician" {...form.getInputProps('technician_name')} />
          </SimpleGrid>
          <Textarea label="Raw notes" required mt="md" minRows={3} {...form.getInputProps('raw_notes')} />
          <Group justify="flex-end" mt="md">
            <Button type="submit" loading={createIntervention.isPending}>
              Create intervention
            </Button>
          </Group>
        </form>
      </Paper>
      <StateView isLoading={interventions.isLoading} error={interventions.error}>
        <div className="tableWrap">
          <Table striped highlightOnHover verticalSpacing="sm">
            <Table.Thead>
              <Table.Tr>
                <Table.Th>Title</Table.Th>
                <Table.Th>Status</Table.Th>
                <Table.Th>Customer</Table.Th>
                <Table.Th>Hours</Table.Th>
                <Table.Th>Report</Table.Th>
                <Table.Th />
              </Table.Tr>
            </Table.Thead>
            <Table.Tbody>
              {interventions.data?.map((intervention) => (
                <Table.Tr key={intervention.id}>
                  <Table.Td>{intervention.title}</Table.Td>
                  <Table.Td>{intervention.status}</Table.Td>
                  <Table.Td>{intervention.customer_id}</Table.Td>
                  <Table.Td>{intervention.hours_used}</Table.Td>
                  <Table.Td>{intervention.generated_report ? 'Ready' : 'Missing'}</Table.Td>
                  <Table.Td>
                    <Button
                      size="xs"
                      variant="light"
                      onClick={() => generateReport.mutate(intervention.id)}
                      loading={generateReport.isPending}
                    >
                      Generate report
                    </Button>
                  </Table.Td>
                </Table.Tr>
              ))}
            </Table.Tbody>
          </Table>
        </div>
      </StateView>
    </>
  );
}
